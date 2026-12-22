from game_data import data
from random import choice
import art


def keep_going(a: int, b: int) -> bool:

    your_choose = input("Who has more followers? Type 'A' or 'B':\n").upper().strip()
    while your_choose not in ["A", "B"]:
        your_choose = input("Who has more followers? Type 'A' or 'B'\n:").upper().strip()

    if your_choose == "A":
        if a > b:
            return True
        else:
            return False
    else:
        if b > a:
            return True
        else:
            return False


def game():

    lives = 0
    print(art.logo)

    option_a = choice(data)
    # print(option_a["follower_count"]) ## for debugging use it
    print(
        f"Compare A: {option_a["name"]}, a {option_a["description"]}, from {option_a["country"]}."
    )

    print(art.vs)

    option_b = choice(data)
    # print(option_b["follower_count"]) ## for debugging use it
    print(
        f"Compare B: {option_b["name"]}, a {option_b["description"]}, from {option_b["country"]}."
    )
    go_playin = keep_going(option_a["follower_count"], option_b["follower_count"])

    print("\n" * 30)

    while go_playin:
        lives += go_playin
        print(f"Yout lives: {lives}")
        option_a = option_b
        print(
            f"Compare A: {option_a["name"]}, a {option_a["description"]}, from {option_a["country"]}."
        )
        # followers_a = option_a["follower_count"]
        # print(option_a["follower_count"]) ## for debugging use it
        print(art.vs)

        option_b = choice(data)
        print(
            f"Compare B: {option_b["name"]}, a {option_b["description"]}, from {option_b["country"]}."
        )
        # follwers_b = option_b["follower_count"]
        # print(option_b["follower_count"]) ## for debugging use it

        go_playin = keep_going(option_a["follower_count"], option_b["follower_count"])
        print("\n" * 30)

    print("Game over")


game()
