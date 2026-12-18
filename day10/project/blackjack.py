from art import logo
from random import choice


cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def calculate_score(hand):
    score = sum(hand)
    aces = hand.count(11)

    # Change an Ace from 11 to 1 if the hand would bust.
    while score > 21 and aces > 0:
        score -= 10
        aces -= 1

    return score


def play_round():
    user = []
    computer = []

    for _ in range(2):
        user.append(choice(cards))
        computer.append(choice(cards))

    user_score = calculate_score(user)
    computer_score = calculate_score(computer)

    user_has_blackjack = len(user) == 2 and user_score == 21
    computer_has_blackjack = len(computer) == 2 and computer_score == 21

    if user_has_blackjack or computer_has_blackjack:
        print(f"Your cards: {user}, score: {user_score}")
        print(f"Computer's cards: {computer}, score: {computer_score}")

        if user_has_blackjack and computer_has_blackjack:
            print("Both have Blackjack. It's a draw!")
        elif user_has_blackjack:
            print("Blackjack! You win!")
        else:
            print("The computer has Blackjack. You lose!")

        return

    print(f"Your cards: {user}, current score: {user_score}")
    print(f"Computer's first card: {computer[0]}")

    while user_score < 21:
        hit_or_pass = input(
            "Type 'y' to get another card, or 'n' to stand: "
        ).strip().lower()

        while hit_or_pass not in ["y", "n"]:
            hit_or_pass = input("Please type 'y' or 'n': ").strip().lower()

        if hit_or_pass == "n":
            break

        user.append(choice(cards))
        user_score = calculate_score(user)

        print(f"Your cards: {user}, current score: {user_score}")
        print(f"Computer's first card: {computer[0]}")

    # The computer draws until its score is at least 17.
    if user_score <= 21:
        computer_score = calculate_score(computer)

        while computer_score < 17:
            computer.append(choice(cards))
            computer_score = calculate_score(computer)

    print(f"Your final hand: {user}, final score: {user_score}")
    print(f"Computer's final hand: {computer}, final score: {computer_score}")

    if user_score > 21:
        print("You went over 21. You lose!")
    elif computer_score > 21:
        print("The computer went over 21. You win!")
    elif user_score > computer_score:
        print("You win!")
    elif user_score == computer_score:
        print("It's a draw!")
    else:
        print("You lose!")


print(logo)

while True:
    start = input(
        "Do you want to play Blackjack? Type 'y' or 'n': "
    ).strip().lower()

    while start not in ["y", "n"]:
        start = input("Please type 'y' or 'n': ").strip().lower()

    if start == "n":
        break

    play_round()

print("Goodbye!")


# Fixes applied:
# - Start input is normalized to lowercase and checked before dealing cards.
# - Each new round gets fresh user and computer hands.
# - Scores are recalculated after cards are drawn.
# - Aces can count as 11 or 1 to avoid going over 21 when possible.
# - The computer draws until its score is at least 17.
# - The computer's hand is shown when displaying its cards.
# - Blackjack, busts, wins, losses, and draws are handled separately.