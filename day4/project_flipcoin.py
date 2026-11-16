"""
Create a coin flip program using what you have learnt about randomisation in Python.
It should randomly print "Heads" or "Tails" everytime it is run.
"""

from random import randint
import time
import artcoin


def user_start(user_input) -> int:
    """
    users input a tails or heads and
    it returns a number between 0 or 1
    0 for heads and 1 for tails
    """
    user_digits = 0


    while user_input not in ["tails", "heads"]:
        print("please write... choose tails of heads:")
        user_input = input().lower().rstrip()
    if user_input == "heads":
        return user_digits
    else:
        user_digits = 1
        return user_digits


def throwing_coin_machine() -> int:
    # Heads 0, Tails
    """give a random number between 0 and 1 inclusive"""
    randomness = randint(0, 1)
    return randomness


def action_machine_prints(zero_or_one: int) -> None:
    '''
    give images of the throwing coin
    '''
     # Heads 0, Tails
    randomness = randint(0, 1)
    print(artcoin.coinflip)
    print(f"Coin is being throwing ", end="")
    time.sleep(1)
    print(f"is flying now")
    time.sleep(0.5)
    print(f"\r.1")
    time.sleep(1)
    print(f"\r...2")
    time.sleep(1.2)
    print(f"\r......3")
    time.sleep(2)
    print("Machine result is: ")
    print(artcoin.coin_content[zero_or_one]) 
    time.sleep(2)

def action_images_user_prints(user_choose: int) -> None:
    '''
    give the result of the throwing coin
    '''
     # Heads 0, Tails

    print("You chose")
    time.sleep(1)
    print(artcoin.coin_content[user_choose]) 
    time.sleep(2)

def results(machine: int, user: int) -> int:
    if (user == 0 and machine == 0):
       print("You guess. both thrown heads")
       return 1
    elif user == 1 and machine == 1:
       print("You guess. both thrown tails")
       return 1
    else:
       print("You didn't guess what machine thrown")
       return 0



def game ():
    user_choice = user_start(input("Take a guess... choose tails of heads:\n").lower().rstrip())
    machine_throwing = throwing_coin_machine()
    action_images_user_prints(user_choice)
    action_machine_prints(machine_throwing)
    score = results(machine=machine_throwing, user=user_choice)
    if score:
        print("you win")
    else:
        print("Game over")

game()




