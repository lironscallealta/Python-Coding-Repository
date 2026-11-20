"""Randomly pick a friend to pay the bill."""

import random
from time import sleep

def play_who_pays(friends: list[str]) -> None:
    # Keep the original list available when removing friends during the game.
    friends = friends.copy()
    who_pays_message = "Here's who's paying"

    while friends:
        if len(friends) == 1:
            print(f"Of course, {friends[0]} has to pay!")
            break

        # You can also pick an index with random.randint(0, len(friends) - 1).
        print("Friends at the table:")

        for i in range(len(friends)):
            print(f"{i + 1}- {friends[i]}")
        sleep(1)
        who_pays_name = random.choice(friends)
        print("Let's see who's paying the bill today!")
        print(f"{who_pays_message}: {who_pays_name}")
        playing = input("Do you want to keep playing [Y/N]: ").rstrip().upper()
        # Ask again until the answer is Y or N.
        while playing not in ["Y", "N"]:
            playing = input("Do you want to keep playing [Y/N]: ").rstrip().upper()
        if playing == "N":
            print("See you next time!")
            break

        print(f"{who_pays_name} is out of the next round.")
        sleep(1)
        # Remove the selected friend so they cannot be picked in the next round.
        friends.remove(who_pays_name)


school_friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
work_friends = ["Sofia", "Lucas", "Valentina", "Martin"]

play_who_pays(school_friends)
