"""
Puzzle definitions and solving system
"""


class Puzzle:
    """Represents a puzzle"""
    
    def __init__(self, puzzle_id, name, description, puzzle_type, correct_answer=None, required_items=None, reward_item=None):
        self.puzzle_id = puzzle_id
        self.name = name
        self.description = description
        self.puzzle_type = puzzle_type  # riddle, math, logic, item_combination
        self.correct_answer = correct_answer
        self.required_items = required_items or []
        self.reward_item = reward_item
        self.solved = False
    
    def check_solution(self, answer):
        """Check if the answer is correct"""
        if self.correct_answer is None:
            return False
        if isinstance(self.correct_answer, list):
            return answer.lower() in [ans.lower() for ans in self.correct_answer]
        return answer.lower() == self.correct_answer.lower()
    
    def __str__(self):
        return f"Puzzle: {self.name}"


# Puzzle library (expanded with more puzzles)
PUZZLE_LIBRARY = {
    "riddle_1": Puzzle(
        puzzle_id="riddle_1",
        name="The Sphinx's Riddle",
        description="What has keys but no locks, space but no room, and you can enter but can't go inside?",
        puzzle_type="riddle",
        correct_answer=["keyboard", "piano"]
    ),
    "riddle_2": Puzzle(
        puzzle_id="riddle_2",
        name="The Ancient Riddle",
        description="I speak without a mouth and hear without ears. I have no body, but come alive with wind. What am I?",
        puzzle_type="riddle",
        correct_answer=["echo"]
    ),
    "math_1": Puzzle(
        puzzle_id="math_1",
        name="Mathematical Puzzle",
        description="If you have 5 locked doors and 3 keys, and each key unlocks exactly 1 door, what is the minimum number of keys you need to open at least 1 door?",
        puzzle_type="math",
        correct_answer=["1", "one"]
    ),
    "logic_1": Puzzle(
        puzzle_id="logic_1",
        name="The Logic Gate",
        description="You are in a room with three doors. Door 1 leads to exit. Door 2 leads back to the entrance. Door 3 is locked. There are three guards. One always tells the truth, one always lies, and one answers randomly. What question would you ask to find the exit?",
        puzzle_type="logic",
        correct_answer=["If I asked another guard which door leads to the exit, which would they point to?", "ask two doors same question"]
    ),
    "item_puzzle_1": Puzzle(
        puzzle_id="item_puzzle_1",
        name="The Key to Freedom",
        description="Use the golden key to unlock the main chamber.",
        puzzle_type="item_combination",
        required_items=["Golden Key"],
        reward_item="Freedom"
    ),
    "riddle_3": Puzzle(
        puzzle_id="riddle_3",
        name="Mirror Riddle",
        description="I have a face but no eyes, hands but no arms. What am I?",
        puzzle_type="riddle",
        correct_answer=["clock", "mirror"]
    ),
    "sequence_1": Puzzle(
        puzzle_id="sequence_1",
        name="Symbol Sequence",
        description="Arrange the symbols in ascending order to reveal the passcode.",
        puzzle_type="logic",
        correct_answer=["alpha beta gamma", "abc"]
    ),
    "final_puzzle": Puzzle(
        puzzle_id="final_puzzle",
        name="The Final Lock",
        description="Enter the final word that opens the main chamber (hint: what everyone seeks).",
        puzzle_type="riddle",
        correct_answer=["freedom"]
    )
}


def get_puzzle(puzzle_id):
    """Get a puzzle from the library"""
    return PUZZLE_LIBRARY.get(puzzle_id)


def create_puzzle(puzzle_id, name, description, puzzle_type, correct_answer=None, required_items=None):
    """Create a new puzzle"""
    return Puzzle(
        puzzle_id=puzzle_id,
        name=name,
        description=description,
        puzzle_type=puzzle_type,
        correct_answer=correct_answer,
        required_items=required_items
    )
