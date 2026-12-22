def is_choice_correct(followers_a: int, followers_b: int) -> bool:
    """Ask the player to choose the account with more followers."""
    player_choice = input("Who has more followers? Type 'A' or 'B':\n").strip().upper()

    while player_choice not in ["A", "B"]:
        player_choice = input("Please choose 'A' or 'B':\n").strip().upper()

    if player_choice == "A":
        return followers_a > followers_b

    return followers_b > followers_a


def format_account(account) -> str:
    """Format strings with information"""
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"Compare A: {name} {description}, from {country})."