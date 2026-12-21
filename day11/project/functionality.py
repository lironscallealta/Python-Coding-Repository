from guess_number import number_to_guess
from messages import msjs, dificulty

def do_you_guess_or_not(number: int) -> bool:
    global number_to_guess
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