"""
Create a coin flip program using what you have learnt about randomisation in Python.
It should randomly print "Heads" or "Tails" everytime it is run.
"""

from random import randint
import time
import artcoin


def user_start(user_choose) -> int:
    user_digits = 0

    while user_choose not in ["tails", "heads"]:
        print("please write... choose tails of heads")
        user_choose = input().lower().rstrip()
    if user_choose == "heads":
        return user_digits
    else:
        user_digits = 1
        return user_digits


def throwing() -> int:
    # Heads 0, Tails 1
    randomness = randint(0, 1)
    return randomness


def action(zero_or_one: int) -> str:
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
    return artcoin.coinflip[zero_or_one]


print("Take a guess... choose tails of heads")
user = input().lower().rstrip()
decision = user_start(user)
print("You chose:")
print(artcoin.coin_content[decision])