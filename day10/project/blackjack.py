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
win_or_lose = ""
finished_as_started = False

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
        win_or_lose = "Lose"
        finished_as_started = True
        

    elif len(user) == 2 and user_result == black_jack_win:
        win_or_lose = "Wins"
        finished_as_started = True        
        

    if finished_as_started:
        print(f"You {win_or_lose}!", end= " ")
        print(f"Your cards: {user}, current score: {user_result}")
        user.clear()
        computer.clear()
        continue
    else:
        print(f"Your cards: {user}, current score: {user_result}")
        print(f"Computer's first card: {computer[0]}")
        finished_as_started = False
        
    while True:

        again = input("Type 'y' to get another card, type 'n' to pass: ").lower().strip()

        if again == "y":
            new_card_user = choice(cards)
            user.append(new_card_user)        
      
        elif again == "n":
            if sum(computer) < 17:
                computer.append(choice(cards))        
                user_result = sum(user)
        
        user_result = sum(user)
        computer_result = sum(computer)

        if sum(user) > black_jack_win or sum(computer) == black_jack_win:
            win_or_lose = "Lose"
            print(f"You {win_or_lose}!.", end= " ")
            print(f"Computer cards: {user}, current score: {user_result}")
            continue
                
        if again:
            print(f"Your cards: {user}, current score: {user_result}")
            print(f"Computer's first card: {computer[0]}")
        else:            
            if (black_jack_win - computer_result) < (black_jack_win - user_result):
                win_or_lose = "Lose"
                print(f"You {win_or_lose}!.", end= " ")
            else:
                win_or_lose = "Win"
                print(f"You {win_or_lose}!.", end= " ")            
            print(f"Your cards: {user}, current score: {user_result}")
            print(f"Computer's final hand: {computer}, final score: {computer_result}")   


