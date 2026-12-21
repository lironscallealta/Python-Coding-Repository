import art
import messages as ms
from random import randint

level = ["easy", "hard"]
again = True
lives = 0
msj_attemps = f"You have {lives} attempts remaining to guess the number."
number_to_guess = randint(1, 100)
guess = -1


# messages
# logo game
print(f"{art.game_name}")
# msj wellcome
print(f"{ms.msj[ms.wellcome]}")
# msj with rules
print(f"{ms.msj[ms.rules]}")


# level options
level_selection = input(f"{ms.msj[ms.dificulty]}:\n")
while level_selection not in level:
    level_selection = input(f"{ms.msj[ms.dificulty]}:\n").lower().strip()

if level_selection == "hard":
    lives = 5
if level_selection == "easy":
    lives = 10

while guess != number_to_guess:
    guess = input("Make a guess: ")
    while not guess.isdigit():
        guess = input("Please write a number\nMake a guess: ")
