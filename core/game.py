"""
Main game engine with color support and autosave
"""

from colorama import init as colorama_init, Fore, Style
from config.settings import (
    GAME_TITLE, GAME_VERSION, TOTAL_ROOMS, START_ROOM, FINAL_ROOM,
    WELCOME_MESSAGE, HELP_MESSAGE, VALID_DIRECTIONS, DIRECTION_OPPOSITES
)
from core.player import Player, Item
from data.rooms import RoomManager
from data.items import create_item
from data.npcs import get_npc
from data.puzzles import get_puzzle
from utils.save_load import SaveManager
from utils.helpers import parse_command, capitalize_direction, print_header, print_success, print_error, print_info


# Initialize colorama
colorama_init(autoreset=True)


class GameEngine:
    """Main game engine"""
    
    def __init__(self, player_name="Player", autosave=True):
        self.player = Player(name=player_name)
        self.room_manager = RoomManager()
        self.save_manager = SaveManager()
        self.is_running = False
        self.game_over = False
        self.victory = False
        self.autosave = autosave
    
    def start_game(self):
        """Start a new game"""
        self.is_running = True
        self.print_welcome_message()
        self.main_loop()
    
    def main_loop(self):
        """Main game loop"""
        while self.is_running and not self.game_over and not self.victory:
            try:
                self.display_current_room()
                command = input("\n> ").strip()
                
                if not command:
                    continue
                
                self.process_command(command)
                self.player.turns += 1
                
            except KeyboardInterrupt:
                self.quit_game()
            except Exception as e:
                print_error(f"Error: {str(e)}")
    
    def process_command(self, command):
        """Process player command"""
        action, target = parse_command(command)
        
        # Navigation
        if action in ['go', 'move'] or action in VALID_DIRECTIONS:
            self.handle_movement(action, target)
        
        # Inventory
        elif action == 'inventory':
            self.handle_inventory()
        
        elif action in ['take', 'get', 'pick']:
            self.handle_take_item(target)
        
        elif action in ['drop', 'leave']:
            self.handle_drop_item(target)
        
        # Interaction
        elif action == 'look':
            self.display_current_room()
        
        elif action == 'examine':
            self.handle_examine(target)
        
        elif action in ['talk', 'speak', 'chat']:
            self.handle_talk(target)
        
        elif action == 'use':
            self.handle_use_item(target)
        
        elif action == 'solve':
            self.handle_solve(target)
        
        # Game control
        elif action == 'help':
            print_info(HELP_MESSAGE)
        
        elif action == 'status':
            print(self.player.get_status())
        
        elif action == 'save':
            self.handle_save()
        
        elif action == 'load':
            self.handle_load()
        
        elif action == 'quit' or action == 'exit':
            self.quit_game()
        
        else:
            print_error("Unknown command. Type 'help' for available commands.")
    
    def handle_movement(self, action, target):
        """Handle player movement"""
        # Determine direction
        if action in VALID_DIRECTIONS:
            direction = action
        else:
            direction = target if target else action
        if not direction:
            print_error("Move where? Specify a direction.")
            return
        direction = direction.lower()
        
        if direction not in VALID_DIRECTIONS:
            print_error("Invalid direction. Use: north, south, east, west, up, down")
            return
        
        current_room = self.room_manager.get_room(self.player.current_room)
        
        # Check if locked
        can_exit, message = current_room.can_exit(direction)
        if not can_exit:
            print_error(f"Cannot go {direction}: {message}")
            return
        
        # Check if exit exists
        if direction not in current_room.exits:
            print_error(f"You cannot go {direction} from here.")
            return
        
        next_room_num = current_room.exits[direction]
        if not self.room_manager.has_room(next_room_num):
            print_error("That room doesn't exist!")
            return
        
        self.player.move_to_room(next_room_num)
        print_success(f"You move {capitalize_direction(direction)}...\n")

        # Autosave after movement if enabled
        if self.autosave:
            game_state = self._build_game_state()
            success, message = self.save_manager.autosave(self.player, game_state)
            if success:
                print_info("(Autosaved)")
    
    def handle_take_item(self, item_name):
        """Handle taking an item"""
        if not item_name:
            print_error("Take what?")
            return
        
        current_room = self.room_manager.get_room(self.player.current_room)
        has_item, item = current_room.remove_item(item_name)
        
        if not has_item:
            print_error(f"There is no '{item_name}' here.")
            return
        
        success, message = self.player.inventory.add_item(item)
        if success:
            print_success(f"You picked up the {item.name}.")
        else:
            print_error(message)
            current_room.add_item(item)  # Put it back
    
    def handle_drop_item(self, item_name):
        """Handle dropping an item"""
        if not item_name:
            print_error("Drop what?")
            return
        
        # Attempt to get item object before removal
        item_obj = self.player.inventory.get_item(item_name)
        success, message = self.player.inventory.remove_item(item_name)
        if success:
            current_room = self.room_manager.get_room(self.player.current_room)
            if item_obj:
                current_room.add_item(item_obj)
            print_success(f"You dropped the {item_name}.")
        else:
            print_error(message)
    
    def handle_inventory(self):
        """Handle inventory display"""
        print(self.player.inventory.get_inventory_display())
    
    def handle_examine(self, target):
        """Handle examining an object"""
        if not target:
            print_error("Examine what?")
            return
        
        current_room = self.room_manager.get_room(self.player.current_room)
        
        # Check items
        item = current_room.get_item(target)
        if item:
            print_info(f"{item.name}: {item.description}")
            return
        
        # Check inventory
        item = self.player.inventory.get_item(target)
        if item:
            print_info(f"{item.name}: {item.description}")
            return
        
        # Check NPCs
        npc = current_room.get_npc(target)
        if npc:
            print_info(f"{npc.name}: {npc.description}")
            return
        
        print_error(f"You don't see '{target}' here.")
    
    def handle_talk(self, npc_name):
        """Handle talking to NPCs"""
        if not npc_name:
            print_error("Talk to whom?")
            return
        
        current_room = self.room_manager.get_room(self.player.current_room)
        npc = current_room.get_npc(npc_name)
        
        if not npc:
            print_error(f"There is no one named '{npc_name}' here.")
            return
        
        dialogue = npc.get_dialogue()
        print_header(f"\n{npc.name}: ")
        print_info(dialogue)
    
    def handle_use_item(self, item_name):
        """Handle using an item"""
        if not item_name:
            print_error("Use what?")
            return
        
        if not self.player.inventory.has_item(item_name):
            print_error(f"You don't have '{item_name}'.")
            return
        
        item = self.player.inventory.get_item(item_name)
        current_room = self.room_manager.get_room(self.player.current_room)
        
        # Special case: Golden key on room 100
        if self.player.current_room == FINAL_ROOM and item.name.lower() == "golden key":
            print_success("You use the Golden Key to unlock the main chamber...")
            # Attempt to check final puzzle
            final_puzzle = get_puzzle('final_puzzle')
            if final_puzzle and final_puzzle.check_solution('freedom'):
                # Unlock and win
                current_room.unlock_room()
                print_success("The door glows brilliantly and slides open!")
                print_success("\n" + "="*60)
                print_success("CONGRATULATIONS! YOU HAVE ESCAPED THE FREE WORLD!")
                print_success("="*60)
                print_info(f"\nYou completed the game in {self.player.turns} turns!")
                print_info(f"You visited {len(self.player.visited_rooms)} rooms.")
                print_info(f"You solved {len(self.player.solved_puzzles)} puzzles.")
                self.victory = True
                return
            else:
                print_error("The key reacts, but the final lock still requires the correct word to be spoken.")
                return

        print_error(f"You can't use {item.name} here.")
    
    def handle_solve(self, target):
        """Attempt to solve a puzzle by id or answer"""
        if not target:
            print_error("Solve what? Provide a puzzle id or answer.")
            return
        # Try to match a puzzle in the current room (simple approach)
        # For now accept direct puzzle ids like 'final_puzzle' or riddle answers
        puzzle = get_puzzle(target)
        if puzzle:
            print_info(puzzle.description)
            answer = input("Enter your answer: ").strip()
            if puzzle.check_solution(answer):
                puzzle.solved = True
                self.player.solve_puzzle(puzzle.puzzle_id)
                print_success("Puzzle solved!")
                # Reward handling could go here
            else:
                print_error("That doesn't seem correct.")
            return
        # Otherwise treat target as an answer to the final puzzle
        final_puzzle = get_puzzle('final_puzzle')
        if final_puzzle and final_puzzle.check_solution(target):
            final_puzzle.solved = True
            self.player.solve_puzzle(final_puzzle.puzzle_id)
            print_success("You spoke the word and the final lock trembles as if accepting your answer.")
            # If at final room and have key, unlock
            if self.player.current_room == FINAL_ROOM and self.player.inventory.has_item('Golden Key'):
                room = self.room_manager.get_room(FINAL_ROOM)
                room.unlock_room()
                print_success("The main chamber unlocks!")
                self.victory = True
            return
        print_error("No such puzzle found and the answer didn't match known puzzles.")
    
    def handle_save(self):
        """Handle saving the game"""
        save_name = input("Enter save name (default: save_1): ").strip() or "save_1"
        game_state = self._build_game_state()
        success, message = self.save_manager.save_game(self.player, game_state, save_name)
        if success:
            print_success(message)
        else:
            print_error(message)
    
    def handle_load(self):
        """Handle loading a game"""
        saves = self.save_manager.get_save_files()
        if not saves:
            print_error("No save files found.")
            return
        
        print_header("Available saves:")
        for save in saves:
            print_info(f"  - {save}")
        
        save_name = input("Enter save name to load (or 'autosave'): ").strip()
        if not save_name:
            print_error("No save name provided.")
            return
        success, data = self.save_manager.load_game(save_name)
        if not success:
            print_error(data)
            return
        # Reconstruct player state
        try:
            p = data.get('player', {})
            self.player.name = p.get('name', self.player.name)
            self.player.health = p.get('health', self.player.health)
            self.player.max_health = p.get('max_health', self.player.max_health)
            self.player.current_room = p.get('current_room', self.player.current_room)
            self.player.visited_rooms = set(p.get('visited_rooms', list(self.player.visited_rooms)))
            self.player.solved_puzzles = set(p.get('solved_puzzles', list(self.player.solved_puzzles)))
            self.player.discovered_clues = set(p.get('discovered_clues', list(self.player.discovered_clues)))
            self.player.turns = p.get('turns', self.player.turns)
            # Rebuild inventory
            self.player.inventory = self.player.inventory.__class__()  # new empty Inventory
            for it in p.get('inventory', []):
                item_obj = Item(it.get('name'), it.get('description'), item_type=it.get('item_type'))
                # restore optional attributes
                if it.get('use_with'):
                    setattr(item_obj, 'use_with', it.get('use_with'))
                if it.get('puzzle_id'):
                    setattr(item_obj, 'puzzle_id', it.get('puzzle_id'))
                self.player.inventory.add_item(item_obj)
            # Restore game_state for rooms
            game_state = data.get('game_state', {})
            for room_id_str, room_info in game_state.items():
                try:
                    room_id = int(room_id_str)
                except ValueError:
                    room_id = room_id_str
                room = self.room_manager.get_room(room_id)
                if not room:
                    continue
                if isinstance(room_info, dict):
                    if room_info.get('is_locked'):
                        room.lock_room(room_info.get('lock_reason', 'Locked'))
                    else:
                        room.unlock_room()
                    if room_info.get('puzzle_solved'):
                        room.puzzle_solved = True
            print_success(f"Loaded {save_name}. Game restored.")
        except Exception as e:
            print_error(f"Error restoring save: {str(e)}")
    
    def _build_game_state(self):
        """Build a minimal game state capturing room locks and puzzles"""
        state = {}
        for room_num, room in self.room_manager.rooms.items():
            state[str(room_num)] = {
                'is_locked': room.is_locked,
                'lock_reason': room.lock_reason,
                'puzzle_solved': getattr(room, 'puzzle_solved', False)
            }
        return state
    
    def display_current_room(self):
        """Display current room information"""
        current_room = self.room_manager.get_room(self.player.current_room)
        print_header(current_room.get_room_display())
    
    def print_welcome_message(self):
        """Print welcome message"""
        print_header(WELCOME_MESSAGE)
        player_name = input("What is your name? ").strip() or "Traveler"
        self.player.name = player_name
        print_success(f"\nWelcome, {self.player.name}!\n")
    
    def quit_game(self):
        """Quit the game"""
        confirm = input("Are you sure you want to quit? (y/n): ").lower()
        if confirm == 'y':
            print_success("Thanks for playing! Goodbye.")
            self.is_running = False
        else:
            print_info("Welcome back!")
