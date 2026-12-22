import art
from messages import GUESS_PROMPT, MESSAGES
from random import randint
from time import sleep

from game_logic import (
    get_valid_number,
    is_correct_guess,
    set_difficulty,
    show_guess_hint,
    show_welcome_message,
)



def play_guessing_game() -> None:
    """Run one round of the number guessing game."""
    
    has_won = False

    secret_number = randint(1, 100)

    show_welcome_message()
    remaining_attempts = set_difficulty()
    print(f"You have {remaining_attempts} attempts remaining to guess the number.")

    while not has_won and remaining_attempts != 0:
        guess_input = input(f"{MESSAGES[GUESS_PROMPT]}: ")
        player_guess = get_valid_number(guess_input)
        has_won = is_correct_guess(
            player_guess=player_guess,
            secret_number=secret_number,
        )
        show_guess_hint(player_guess, secret_number)

        if not has_won:
            remaining_attempts -= 1
            print(f"Your remaining attempts: {remaining_attempts}")

    if remaining_attempts == 0:
        print("You lose!")
    else:
        print("You win!")
        sleep(1)
        print(art.WINNER_ART)


play_guessing_game()
