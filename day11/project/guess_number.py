import art
import messages as ms
from random import randint

level = ["easy", "hard"]
again = True
lives = 0
msj_attemps = f"You have {lives} attempts remaining to guess the number."
win = False
guess = -1


def guessing(number: int) -> bool:
    number_to_guess = randint(1, 100)
    if number == number_to_guess:
        return True
    else:
        return False


# messages
# logo game
print(f"{art.game_name}")
# msj wellcome
print(f"{ms.msjs[ms.wellcome]}")
# msj with rules
print(f"{ms.msjs[ms.rules]}")

def is_number(anything: int|str) -> int:
    try:
        return int(anything)
    except ValueError:
        print("Something wrong")
        anything = input("Please write a number\nMake a guess: ")
        return is_number(anything)

    



# level options
level_selection = input(f"{ms.msjs[ms.dificulty]}:\n")
while level_selection not in level:
    level_selection = input(f"{ms.msjs[ms.dificulty]}:\n").lower().strip()

if level_selection == "hard":
    lives = 5
if level_selection == "easy":
    lives = 10

while not win:
    print(f"{ms.msjs[ms.choose_number]}")
    guess = input("Make a guess: ")
    is_number(guess)
    print("OFFF")

  


    
    
#   while not guess.isdigit():
#         print(f"{ms.msjs[ms.choose_number]}")
#         guess = input(f"Make a guess: ")

#     guess = int(guess)
#     guessing(guess)
            


