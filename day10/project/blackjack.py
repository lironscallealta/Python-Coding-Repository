"""
Blackjack Project

Choose a difficulty:
- Normal: Use all the hints.
- Hard: Use hints 1, 2, and 3.
- Extra Hard: Use hints 1 and 2.
- Expert: Use only hint 1.

House Rules:
- The deck is unlimited; drawn cards are not removed.
- There are no jokers.
- Jack, Queen, and King are worth 10 points.
- An Ace is worth 11 or 1 point.
- Every card has an equal chance of being drawn.
- The computer is the dealer.

Use this list as the deck:

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
"""

from art import logo
from random import choice

print(logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
user = []
computer = []
should_play = True
black_jack_win = 21
amount_starting_cards = 2

while should_play:

    start = (
        input(
            "Do you want to play a game of Blackjack?\nChoose anything to continue or 'n': "
        )
        .lower()
        .strip()
    )
    if start == "N":
        should_play = False

    for card in range(amount_starting_cards):
        user.append(choice(cards))    
        computer.append(choice(cards))
    

    user_result = sum(user)
    computer_result = sum(computer)

    if len(computer) == 2 and computer_result == black_jack_win:
        print(f"You Lose!.", end= " ")
        print(f"Computer cards: {user}, current score: {user_result}")
        continue

    elif len(user) == 2 and user_result == black_jack_win:
        print(f"You wins!", end= " ")
        print(f"Your cards: {user}, current score: {user_result}")
        continue
    
    print(f"Your cards: {user}, current score: {user_result}")
    print(f"Computer's first card: {computer[0]}")



    again = input("Type 'y' to get another card, type 'n' to pass: ").lower().strip()

    if again == "y":
        new_card_user = choice(cards)
        user.append(new_card_user)
        computer.append(choice(cards))
        user_result = sum(user)
        computer_result = sum(computer)

    print(f"Your cards: {user}, current score: {user_result}")
    print(f"Computer's first card: {computer[0]}")

    if computer_result == black_jack_win:
        print("computer wins")
    elif user_result == black_jack_win and not computer_result == black_jack_win:
        print("You win")
