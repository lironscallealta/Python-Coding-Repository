from messages import MESSAGES, DIFFICULTY, WELCOME, RULES, GUESS_PROMPT
import art
from time import sleep

EASY_ATTEMPTS = 10
HARD_ATTEMPTS = 5


def is_correct_guess(player_guess: int, secret_number: int) -> bool:
    """Return whether the player's guess matches the secret number."""

    if player_guess == secret_number:
        return True
    else:
        return False


def set_difficulty() -> int:
    """Ask for a difficulty and return the available attempts."""

    available_difficulties = ["easy", "hard"]
    selected_difficulty = input(f"{MESSAGES[DIFFICULTY]}:\n")

    while selected_difficulty not in available_difficulties:
        selected_difficulty = input(f"{MESSAGES[DIFFICULTY]}:\n").lower().strip()
    if selected_difficulty == "hard":
        return HARD_ATTEMPTS  # 5
    else:
        return EASY_ATTEMPTS  # 10


def get_valid_number(value_to_convert: int | str) -> int:
    """Convert the input to an integer, asking again if it is invalid."""

    try:
        return int(value_to_convert)
    except ValueError:
        print("Something wrong")
        value_to_convert = input("Please write a number\nMake a guess: ")
        return get_valid_number(value_to_convert)


def show_welcome_message() -> None:
    """Display the game title, rules, and guess prompt."""

    print(f"{art.GAME_TITLE_ART}")
    print(f"{MESSAGES[WELCOME]}")
    print(f"{MESSAGES[RULES]}")
    print(f"{MESSAGES[GUESS_PROMPT]}")


def show_guess_hint(player_guess: int, target_number: int) -> None:
    """Display a hint based on how close the guess is to the target."""
    distance = abs(target_number - player_guess)
    if distance == 0:
        return  # get out
     
    if distance < 3:
        print("OMG! You're almost there! ", end="The Number is ")
    elif distance < 6:
        print("You're getting closer! ", end="The Number is ")
    elif distance < 11:
        print("You're getting close, but still far. ", end="The number is ")
    else:
        print("Number is ", end="")

    if player_guess > target_number:
        print("lower")
    else:
        print("higher")

    sleep(1)

