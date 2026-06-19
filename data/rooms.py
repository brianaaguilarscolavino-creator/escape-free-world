"""
Room definitions - All 100 rooms (themed groups and improved placements)
"""

from core.room import Room
from data.npcs import get_npc
from data.items import create_item


class RoomManager:
    """Manages room creation and retrieval"""
    
    def __init__(self):
        self.rooms = {}
        self._initialize_rooms()
    
    def _initialize_rooms(self):
        """Initialize all 100 rooms with themed clusters"""
        # Rooms 1-10: Intro / Tutorial
        room1 = Room(1, "Starting Chamber", "You wake up in a cold, mysterious chamber. Dim lights flicker from the ceiling.")
        room1.add_exit('north', 2)
        room1.add_exit('east', 3)
        room1.add_exit('west', 4)
        room1.add_item(create_item("flashlight"))
        room1.add_npc(get_npc("mysterious_figure"))
        self.rooms[1] = room1

        room2 = Room(2, "Long Corridor", "A long hallway stretches before you. Shadows dance on the walls.")
        room2.add_exit('south', 1)
        room2.add_exit('north', 5)
        room2.add_exit('east', 6)
        room2.add_item(create_item("notebook"))
        self.rooms[2] = room2

        room3 = Room(3, "Dusty Library", "Shelves of ancient books surround you. The air smells of old paper and mystery.")
        room3.add_exit('west', 1)
        room3.add_exit('north', 7)
        room3.add_exit('south', 8)
        room3.add_item(create_item("diary_page"))
        room3.add_npc(get_npc("wise_elder"))
        self.rooms[3] = room3

        room4 = Room(4, "Guardhouse", "This appears to be where guards rest. A worn table and chairs are the only furniture.")
        room4.add_exit('east', 1)
        room4.add_exit('south', 9)
        room4.add_item(create_item("rope"))
        room4.add_npc(get_npc("old_guard"))
        self.rooms[4] = room4

        room5 = Room(5, "Laboratory", "Scientific equipment fills the shelves. A computer terminal glows in the corner.")
        room5.add_exit('south', 2)
        room5.add_exit('north', 10)
        room5.add_exit('east', 11)
        room5.add_item(create_item("lockpick"))
        self.rooms[5] = room5

        room6 = Room(6, "Kitchen", "An old kitchen with rusty utensils hanging on the walls. Everything is cold and silent.")
        room6.add_exit('west', 2)
        room6.add_exit('south', 3)
        room6.add_exit('north', 12)
        room6.add_item(create_item("mirror"))
        self.rooms[6] = room6

        room7 = Room(7, "Archive Room", "Records and documents are stacked everywhere. This place holds many secrets.")
        room7.add_exit('south', 3)
        room7.add_exit('east', 13)
        room7.add_item(create_item("ancient_coin"))
        self.rooms[7] = room7

        room8 = Room(8, "Treasury", "A room filled with golden artifacts and precious items. Something valuable must be hidden here.")
        room8.add_exit('north', 3)
        room8.add_exit('west', 14)
        room8.add_item(create_item("rusty_key"))
        self.rooms[8] = room8

        room9 = Room(9, "Armory", "Weapons and armor line the walls. This is clearly a place of conflict.")
        room9.add_exit('north', 4)
        room9.add_exit('east', 15)
        self.rooms[9] = room9

        room10 = Room(10, "Observatory", "A massive telescope points toward the ceiling. Stars are mapped on the walls.")
        room10.add_exit('south', 5)
        room10.add_exit('north', 16)
        room10.add_exit('east', 17)
        self.rooms[10] = room10

        # Rooms 11-30: Puzzle cluster A
        for i in range(11, 31):
            room = Room(i, f"Puzzle Chamber {i}", f"This chamber contains clues and puzzles related to pattern {i}.")
            # Connect sequentially and add some cross links
            room.add_exit('south', i - 1)
            if i < 30:
                room.add_exit('north', i + 1)
            if i % 4 == 0 and i + 5 <= 100:
                room.add_exit('east', i + 5)
            if i % 6 == 0 and i - 3 > 0:
                room.add_exit('west', i - 3)
            # Place items occasionally
            if i % 5 == 0:
                room.add_item(create_item("password_note"))
            self.rooms[i] = room

        # Rooms 31-50: NPC cluster and increasing difficulty
        for i in range(31, 51):
            room = Room(i, f"NPC Hall {i}", f"You enter a hall where travelers and guardians may offer clues in room {i}.")
            room.add_exit('south', i - 1)
            if i < 50:
                room.add_exit('north', i + 1)
            if i % 7 == 0 and i + 7 <= 100:
                room.add_exit('east', i + 7)
            if i % 5 == 0 and i - 4 > 0:
                room.add_exit('west', i - 4)
            # Add NPCs at certain spots
            if i in (33, 37, 42, 45):
                room.add_npc(get_npc("friendly_traveler"))
            if i == 50:
                room.add_npc(get_npc("nervous_scientist"))
                # mark room 50 as dangerous (lock or hazard handled at gameplay level)
            self.rooms[i] = room

        # Rooms 51-70: Environmental puzzles
        for i in range(51, 71):
            room = Room(i, f"Environment {i}", f"This area requires tools or environmental interactions in room {i}.")
            room.add_exit('south', i - 1)
            if i < 70:
                room.add_exit('north', i + 1)
            if i % 2 == 0:
                room.add_item(create_item("rope"))
            if i % 3 == 0:
                room.add_item(create_item("flashlight"))
            self.rooms[i] = room

        # Rooms 71-90: Combination puzzles and multi-step locks
        for i in range(71, 91):
            room = Room(i, f"Combination Room {i}", f"Complex locks and multi-step puzzles are found here: {i}.")
            room.add_exit('south', i - 1)
            if i < 90:
                room.add_exit('north', i + 1)
            if i % 5 == 0:
                room.add_item(create_item("lockpick"))
            if i % 6 == 0:
                room.add_item(create_item("mirror"))
            self.rooms[i] = room

        # Rooms 91-99: Final approach
        for i in range(91, 100):
            room = Room(i, f"Threshold {i}", f"You feel the air change as you approach the main chamber: {i}.")
            room.add_exit('south', i - 1)
            room.add_exit('north', 100 if i == 99 else i + 1)
            if i == 95:
                # Place the golden key here after a sequence of puzzles
                room.add_item(create_item("golden_key"))
            self.rooms[i] = room

        # Room 100: Main Chamber (The Escape!) - locked until player has golden key and final puzzle solved
        room100 = Room(100, "Main Chamber - The Exit", "You stand in the main chamber. A golden door glows with an otherworldly light. This is your path to freedom!")
        room100.add_exit('south', 99)
        room100.lock_room("This chamber is sealed until you have the golden key and solve the final puzzle.")
        self.rooms[100] = room100

        # Ensure connectivity for room 1->...
        # A few cross links to avoid a strict linear path
        self.rooms[2].add_exit('west', 4)
        self.rooms[3].add_exit('east', 6)
        self.rooms[5].add_exit('west', 2)

    def get_room(self, room_num):
        """Get a room by number"""
        return self.rooms.get(room_num)
    
    def get_total_rooms(self):
        """Get total number of rooms"""
        return len(self.rooms)
    
    def has_room(self, room_num):
        """Check if a room exists"""
        return room_num in self.rooms
