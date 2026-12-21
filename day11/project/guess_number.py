import art
from messages import choose_number, dificulty, levels, msjs, rules , wellcome
from random import randint

again = True
lives = -1
msj_attemps = f"You have {lives} attempts remaining to guess the number."
win = False
guess_number = -1

def did_you_guessed_or_not(number: int) -> bool:
    number_to_guess = randint(1, 100)
    if number == number_to_guess:
        return True
    else:
        return False

def how_many_lives() -> int:
    level = ["easy", "hard"]
    level_selection = input(f"{msjs[dificulty]}:\n")
    while level_selection not in level:
        level_selection = input(f"{msjs[dificulty]}:\n").lower().strip()
    if level_selection == "hard":
        return 5
    else:
        return 10

def must_be_a_number(anything: int | str) -> int:
    try:
        return int(anything)
    except ValueError:
        print("Something wrong")
        anything = input("Please write a number\nMake a guess: ")
        return must_be_a_number(anything)


# messages
# logo game
print(f"{art.game_name}")
# msj wellcome
print(f"{msjs[wellcome]}")
# msj with rules
print(f"{msjs[rules]}")

while not win:
    print(f"{msjs[choose_number]}")    
    lives = how_many_lives()
    guess_number = input("Make a guess: ")
    must_be_a_number(guess_number)
  


