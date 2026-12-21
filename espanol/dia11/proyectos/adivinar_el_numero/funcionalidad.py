from mensajes import msjs, dificulty, wellcome, rules, choose_number
import arte as art


def do_you_guess_or_not(your_number_selection: int, number_to_guess_: int) -> bool:

    if your_number_selection == number_to_guess_:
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
        print("Algo salió mal.")
        anything = input("Escribe un número\nIntenta adivinar: ")
        return must_be_a_number(anything)


def wellcoming() -> None:

    print(f"{art.game_name}")
    print(f"{msjs[wellcome]}")
    print(f"{msjs[rules]}")
    print(f"{msjs[choose_number]}")


def give_a_clue(your_guess: int, goal: int) -> None:

    diff = abs(goal - your_guess)
    if diff < 3 and diff != 0:
        print("¡Casi lo tienes!", end=" El número está ")
    elif diff < 6 and diff != 0:
        print("¡Te estás acercando mucho! ", end=" El número está ")
    elif diff < 11 and diff != 0:
        print("Te estás acercando. ", end=" El número está ")
    else:
        print("El número está", end=" ")

    if your_guess > goal:
        print("más abajo")
    else:
        print("más arriba")
