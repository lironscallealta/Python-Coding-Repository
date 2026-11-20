"""
Play a round of rock, paper, scissors against the computer.

I used this small example to understand how nested lists work:

    a, b, c = "a", "b", "c"
    art_game = [[a], [b], [c]]
    print(art_game[0][0])  # a

Each move now has one piece of artwork, so a flat list lets me use
the move's index directly.
"""

from random import randint
from time import sleep

from art_final_project import rock, paper, scissors


def rock_paper_and_scissors():

    score = 0
    cpu = 0

    while not (score >= 4 or cpu >= 4):

        # The same index selects the name and artwork for each move.
        # Index:  0      1      2
        move_art = [rock, paper, scissors]
        moves = ["rock", "paper", "scissors"]

        computer_choice = randint(0, 2)
        your_choice = int(
            input(
                "What do you choose? Enter 0 for rock, 1 for paper, or 2 for scissors.\n"
            )
        )

        while not (0 <= your_choice <= 2):
            your_choice = int(input("Please enter 0, 1, or 2.\n"))

        print(f"You chose {moves[your_choice]}.")
        sleep(0.8)
        print(move_art[your_choice])
        print(f"The computer chose {moves[computer_choice]}.")
        sleep(1.5)
        print(move_art[computer_choice])

        # I wrote down these pairs to work out who wins.
        # Each pair is (your choice, computer choice).
        # Wins:   (0, 2), (1, 0), (2, 1)
        # Losses: (0, 1), (1, 2), (2, 0)
        # A draw happens when both indices match.
        if your_choice == computer_choice:
            print("It's a draw!")
            cpu -= 0.5
            score -= 0.5
            print("Both lose one point -0.5")

        elif your_choice == 0:
            if computer_choice == 2:
                print("You win!")
                score += 1

            else:
                print("You lose!")
                cpu += 1

        elif your_choice == 1:
            if computer_choice == 0:
                print("You win!")
                score += 1
            else:
                print("You lose!")
                cpu += 1

        elif your_choice == 2:
            if computer_choice == 1:
                print("You win!")
                score += 1
            else:
                print("You lose!")
                cpu += 1

        if score < 0 or cpu < 0:
            print("is not allowed score less than zero.")
            
            if score < 0:
                print(f"Score reset to you")
                score = 0

            if cpu < 0:
                print(f"Score reset to CPU")
                cpu = 0

        print(f"Your score: {score}\nCPU: {cpu}")

        if score <= 4:
            print("You Beat The machine")
        elif cpu <= 4:
            print("You loose, so sorry for that...")


# __name__ is a special variable that Python creates for each file.
#
# When you run this file directly, Python sets __name__ to "__main__",
# so the game starts.
#
# When another file imports this file, __name__ is set to the module name.
# The game does not start automatically, so the importing file can choose
# when to call empiezo_juego().

print("Wellcome! Whoever reach 4 point WINS!")
print("listen carrefully... You may find many dificulties...")
print("Getting Ready!")
if __name__ == "__main__":
    rock_paper_and_scissors()
