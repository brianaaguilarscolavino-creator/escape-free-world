"""
Save and load game functionality
"""

import json
import os
from config.settings import SAVES_DIR, SAVE_EXTENSION


class SaveManager:
    """Manages game saves and loads"""
    
    def __init__(self):
        self.saves_dir = SAVES_DIR
        self._create_saves_dir()
    
    def _create_saves_dir(self):
        """Create saves directory if it doesn't exist"""
        if not os.path.exists(self.saves_dir):
            os.makedirs(self.saves_dir)
    
    def save_game(self, player, game_state, save_name="save_1"):
        """Save game state"""
        try:
            save_data = {
                "player": {
                    "name": player.name,
                    "health": player.health,
                    "max_health": player.max_health,
                    "current_room": player.current_room,
                    "visited_rooms": list(player.visited_rooms),
                    "solved_puzzles": list(player.solved_puzzles),
                    "discovered_clues": list(player.discovered_clues),
                    "turns": player.turns,
                    "inventory": [{
                        "name": item.name,
                        "description": item.description,
                        "item_type": item.item_type,
                        "use_with": getattr(item, 'use_with', None),
                        "puzzle_id": getattr(item, 'puzzle_id', None)
                    } for item in player.inventory.items]
                },
                "game_state": game_state
            }
            
            file_path = os.path.join(self.saves_dir, f"{save_name}{SAVE_EXTENSION}")
            with open(file_path, 'w') as f:
                json.dump(save_data, f, indent=2)
            
            return True, f"Game saved to {save_name}"
        except Exception as e:
            return False, f"Error saving game: {str(e)}"
    
    def load_game(self, save_name="save_1"):
        """Load game state"""
        try:
            file_path = os.path.join(self.saves_dir, f"{save_name}{SAVE_EXTENSION}")
            if not os.path.exists(file_path):
                return False, f"Save file '{save_name}' not found"
            
            with open(file_path, 'r') as f:
                save_data = json.load(f)
            
            return True, save_data
        except Exception as e:
            return False, f"Error loading game: {str(e)}"
    
    def get_save_files(self):
        """Get list of all save files"""
        try:
            files = os.listdir(self.saves_dir)
            save_files = [f.replace(SAVE_EXTENSION, '') for f in files if f.endswith(SAVE_EXTENSION)]
            return save_files
        except Exception:
            return []
    
    def delete_save(self, save_name):
        """Delete a save file"""
        try:
            file_path = os.path.join(self.saves_dir, f"{save_name}{SAVE_EXTENSION}")
            if os.path.exists(file_path):
                os.remove(file_path)
                return True, f"Save file '{save_name}' deleted"
            return False, f"Save file '{save_name}' not found"
        except Exception as e:
            return False, f"Error deleting save: {str(e)}"
    
    def autosave(self, player, game_state):
        """Create an autosave named 'autosave'"""
        return self.save_game(player, game_state, save_name="autosave")
