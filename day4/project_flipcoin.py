"""
Guess heads or tails, then see if your guess matches a random coin flip.
"""

import time
from random import randint

import artcoin

LIVES = 0


def user_start(guess_text) -> int:
    """Return 0 for heads or 1 for tails after validating the guess."""

    while guess_text not in ["tails", "heads"]:
        print("Please enter heads or tails:")
        guess_text = input().lower().rstrip()
    if guess_text == "heads":
        return 0
    return 1


def throwing_coin_machine() -> int:
    """Return 0 for heads or 1 for tails at random."""
    coin_result = randint(0, 1)
    return coin_result


def action_machine_prints(coin_result: int) -> None:
    """Show the coin flip animation and reveal the result."""
    print(artcoin.coinflip)
    print("The coin is ", end="")
    time.sleep(0.3)
    print("in the air!")
    time.sleep(0.3)
    print("\r.1")
    time.sleep(0.3)
    print("\r...2")
    time.sleep(0.2)
    print("\r......3")
    time.sleep(0.5)
    print("The coin landed on:")
    print(artcoin.coin_content[coin_result])
    time.sleep(0.5)


def action_images_user_prints(guess_index: int) -> None:
    """Show the side the player guessed."""
    print("You guessed:")
    time.sleep(1)
    print(artcoin.coin_content[guess_index])
    time.sleep(2)


def results(machine: int, user: int) -> int:
    if user == machine:
        if machine == 0:
            side = "heads"
        else:
            side = "tails"

        print(f"You guessed correctly! The coin landed on {side}.")
        return 1

    print("Your guess didn't match the coin flip.")
    return 0


def winning_lifes(score_game: int) -> int:
    if score_game:
        return 1

    return -1


def game_over(is_alive: int) -> bool:
    if is_alive >= 0:
        return True

    return False


def main():

    global LIVES
    while True:
        print(f"You have: {LIVES} lives!\nBeat the machine to keep playing!")
        guess = input("Take a guess: heads or tails?\n").lower().rstrip()
        user_choice = user_start(guess)
        coin_result = throwing_coin_machine()
        action_images_user_prints(user_choice)
        action_machine_prints(coin_result)
        score = results(machine=coin_result, user=user_choice)
        LIVES += winning_lifes(score)
        still_playing = game_over(LIVES)

        if not still_playing:

            print("You lose your last life")
            time.sleep(1)
            print("GAME OVER")
            LIVES = 0
            want_play = input("Do you want to keep playing?\n[Y/N]").upper().rstrip()
            if want_play == "N":
                print("I hope seeing you soon...")
                time.sleep(2)
                break
            if want_play == "Y":
                continue

        if still_playing == 1:
            print(f"You gain +1 life")
            
        else:
            print(f"You lose -1 life")

    print("GAME OVER")


main()
