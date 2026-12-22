from random import choice

import art
from game_data import data


def is_choice_correct(followers_a: int, followers_b: int) -> bool:
    """Ask the player to choose the account with more followers."""
    player_choice = input("Who has more followers? Type 'A' or 'B':\n").strip().upper()

    while player_choice not in ["A", "B"]:
        player_choice = input("Please choose 'A' or 'B':\n").strip().upper()

    if player_choice == "A":
        return followers_a > followers_b

    return followers_b > followers_a


def game() -> None:
    """Run the Higher or Lower follower guessing game."""
    score = 0
    print(art.logo)

    account_a = choice(data)
    print(
        f"Compare A: {account_a['name']} "
        f"({account_a['description']}, from {account_a['country']})."
    )

    print(art.vs)

    account_b = choice(data)
    print(
        f"Compare B: {account_b['name']} "
        f"({account_b['description']}, from {account_b['country']})."
    )

    is_correct = is_choice_correct(
        account_a["follower_count"],
        account_b["follower_count"],
    )

    print("\n" * 30)

    while is_correct:
        score += 1
        print(f"Your score: {score}")

        account_a = account_b
        print(
            f"Compare A: {account_a['name']} "
            f"({account_a['description']}, from {account_a['country']})."
        )

        print(art.vs)

        account_b = choice(data)
        print(
            f"Compare B: {account_b['name']} "
            f"({account_b['description']}, from {account_b['country']})."
        )

        is_correct = is_choice_correct(
            account_a["follower_count"],
            account_b["follower_count"],
        )

        print("\n" * 30)

    print(f"Game over! Your final score is {score}.")


game()
