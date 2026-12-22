from random import choice
import art
from game_data import data
from rules import format_account, is_choice_correct


def game() -> None:
    """Run the Higher or Lower follower guessing game."""
    score = 0
    print(art.logo)

    account_a = choice(data)
    print(f"Compare A: {format_account(account_a)} ")

    print(art.vs)

    account_b = choice(data)

    while account_b == account_a:
        account_b = choice(data)
        
    print(f"Compare B: {format_account(account_b)}")

    is_correct = is_choice_correct(
        account_a["follower_count"],
        account_b["follower_count"],
    )

    print("\n" * 30)

    while is_correct:
        score += 1
        print(f"Your score: {score}")

        account_a = account_b
        print(f"Compare A: {format_account(account_a)} ")

        print(art.vs)

        account_b = choice(data)

        while account_b == account_a:
            account_b = choice(data)

        print(f"Compare B: {format_account(account_b)}")

        is_correct = is_choice_correct(
            account_a["follower_count"],
            account_b["follower_count"],
        )

        print("\n" * 30)

    print(f"Game over! Your final score is {score}.")


game()
