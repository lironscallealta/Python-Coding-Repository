"""
Guess heads or tails, then see if your guess matches a random coin flip.
"""

import time
from random import randint

import artcoin


def user_start(guess_text) -> int:
    """Return 0 for heads or 1 for tails after validating the guess."""
    guess_index = 0

    while guess_text not in ["tails", "heads"]:
        print("Please enter heads or tails:")
        guess_text = input().lower().rstrip()
    if guess_text == "heads":
        return guess_index
    else: 
        guess_index = 1 #tails
        return guess_index


def throwing_coin_machine() -> int:
    """Return 0 for heads or 1 for tails at random."""
    coin_result = randint(0, 1)
    return coin_result


def action_machine_prints(coin_result: int) -> None:
    """Show the coin flip animation and reveal the result."""
    randomness = randint(0, 1)
    print(artcoin.coinflip)
    print("The coin is ", end="")
    time.sleep(1)
    print("in the air!")
    time.sleep(0.5)
    print("\r.1")
    time.sleep(1)
    print("\r...2")
    time.sleep(1.2)
    print("\r......3")
    time.sleep(2)
    print("The coin landed on:")
    print(artcoin.coin_content[coin_result])
    time.sleep(2)


def action_images_user_prints(guess_index: int) -> None:
    """Show the side the player guessed."""
    print("You guessed:")
    time.sleep(1)
    print(artcoin.coin_content[guess_index])
    time.sleep(2)


def results(machine: int, user: int) -> int:
    if user == 0 and machine == 0:
        print("You guessed correctly! The coin landed on heads.")
        return 1
    elif user == 1 and machine == 1:
        print("You guessed correctly! The coin landed on tails.")
        return 1
    else:
        print("Your guess didn't match the coin flip.")
        return 0


def game():
    guess = input("Take a guess: heads or tails?\n").lower().rstrip()
    user_choice = user_start(guess)
    coin_result = throwing_coin_machine()
    action_images_user_prints(user_choice)
    action_machine_prints(coin_result)
    score = results(machine=coin_result, user=user_choice)
    if score:
        print("You win!")
    else:
        print("Game over")


game()
