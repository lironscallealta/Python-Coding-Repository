from mensajes import MESSAGES, DIFFICULTY, WELCOME, RULES, GUESS_PROMPT
import arte as art

EASY_ATTEMPTS = 10
HARD_ATTEMPTS = 5


def is_correct_guess(player_guess: int, secret_number: int) -> bool:
    """Indica si el intento coincide con el número secreto."""

    if player_guess == secret_number:
        return True
    else:
        return False


def set_difficulty() -> int:
    """Pide la dificultad y devuelve los intentos disponibles."""

    available_difficulties = ["easy", "hard"]
    selected_difficulty = input(f"{MESSAGES[DIFFICULTY]}:\n")

    while selected_difficulty not in available_difficulties:
        selected_difficulty = input(f"{MESSAGES[DIFFICULTY]}:\n").lower().strip()
    if selected_difficulty == "hard":
        return HARD_ATTEMPTS
    else:
        return EASY_ATTEMPTS


def get_valid_number(value_to_convert: int | str) -> int:
    """Convierte la entrada a entero y vuelve a pedirla si no es válida."""

    try:
        return int(value_to_convert)
    except ValueError:
        print("Algo salió mal.")
        value_to_convert = input("Escribe un número\nIntenta adivinar: ")
        return get_valid_number(value_to_convert)


def show_welcome_message() -> None:
    """Muestra el título, las reglas y la indicación del juego."""

    print(f"{art.GAME_TITLE_ART}")
    print(f"{MESSAGES[WELCOME]}")
    print(f"{MESSAGES[RULES]}")
    print(f"{MESSAGES[GUESS_PROMPT]}")


def show_guess_hint(player_guess: int, target_number: int) -> None:
    """Muestra una pista según la distancia al número secreto."""

    distance = abs(target_number - player_guess)
    if distance < 3 and distance != 0:
        print("¡Casi lo tienes!", end=" El número está ")
    elif distance < 6 and distance != 0:
        print("¡Te estás acercando mucho! ", end=" El número está ")
    elif distance < 11 and distance != 0:
        print("Te estás acercando. ", end=" El número está ")
    else:
        print("El número está", end=" ")

    if player_guess > target_number:
        print("más abajo")
    else:
        print("más arriba")
