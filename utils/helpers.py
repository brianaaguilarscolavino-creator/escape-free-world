"""
Utility helper functions with colored output helpers
"""

from colorama import Fore, Style, init as colorama_init
import os

# Initialize colorama
colorama_init(autoreset=True)


def clear_screen():
    """Clear the console screen"""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_centered(text, width=60):
    """Print text centered"""
    print(text.center(width))


def parse_command(command):
    """Parse user command into action and target"""
    parts = command.lower().split(maxsplit=1)
    if not parts:
        return None, None
    
    action = parts[0]
    target = parts[1] if len(parts) > 1 else None
    return action, target


def confirm_action(prompt):
    """Ask user for confirmation"""
    while True:
        response = input(f"{prompt} (y/n): ").lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'.")


def print_separator(char="=", length=60):
    """Print a separator line"""
    print(char * length)


def capitalize_direction(direction):
    """Capitalize direction properly"""
    directions = {
        'north': 'North',
        'south': 'South',
        'east': 'East',
        'west': 'West',
        'up': 'Up',
        'down': 'Down'
    }
    return directions.get(direction.lower(), direction)


# Colored printing helpers
def print_header(text):
    print(Fore.CYAN + Style.BRIGHT + text + Style.RESET_ALL)


def print_success(text):
    print(Fore.GREEN + text + Style.RESET_ALL)


def print_error(text):
    print(Fore.RED + text + Style.RESET_ALL)


def print_info(text):
    print(Fore.YELLOW + text + Style.RESET_ALL)
