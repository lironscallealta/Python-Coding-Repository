"""
Adivina si saldrá cara o sello y comprueba si aciertas el lanzamiento aleatorio.
"""

import time
from random import randint

import arte_monedas as artcoin

LIVES = 0


def user_start(guess_text) -> int:
    """Return 0 for cara or 1 for sello after validating the guess."""

    while guess_text not in ["sello", "cara"]:
        print("Please enter cara or sello:")
        guess_text = input().lower().rstrip()
    if guess_text == "cara":
        return 0
    return 1


def throwing_coin_machine() -> int:
    """Return 0 for cara or 1 for sello at random."""
    coin_result = randint(0, 1)
    return coin_result


def action_machine_prints(coin_result: int) -> None:
    """Muestra la animación del lanzamiento y revela el resultado."""
    print(artcoin.coinflip)
    print("La moneda está ", end="")
    time.sleep(0.3)
    print("en el aire!")
    time.sleep(0.3)
    print("\r.1")
    time.sleep(0.3)
    print("\r...2")
    time.sleep(0.2)
    print("\r......3")
    time.sleep(0.5)
    print("La moneda cayó en:")
    print(artcoin.coin_content[coin_result])
    time.sleep(0.5)


def action_images_user_prints(guess_index: int) -> None:
    """Muestra el lado que eligió la persona."""
    print("Elegiste:")
    time.sleep(1)
    print(artcoin.coin_content[guess_index])
    time.sleep(2)


def results(machine: int, user: int) -> bool:
    if user == machine:
        if machine == 0:
            side = "cara"
        else:
            side = "sello"

        print(f"¡Adivinaste! La moneda cayó en {side}.")
        return True

    print("No acertaste el resultado del lanzamiento.")
    return False


def winning_lifes(score_game: bool) -> int:
    if score_game:
        return 1

    return -1


def game_over(is_alive: int) -> bool:
    if is_alive >= 0:
        return True

    return False


def main():

    global LIVES
    while True:
        print(f"Tienes {LIVES} vidas.\n¡Aciértale a la máquina para seguir jugando!")
        guess = input("Take a guess: cara or sello?\n").lower().rstrip()
        user_choice = user_start(guess)
        coin_result = throwing_coin_machine()
        action_images_user_prints(user_choice)
        action_machine_prints(coin_result)
        score = results(machine=coin_result, user=user_choice)
        LIVES += winning_lifes(score)

        if score:
            print("Ganaste +1 vida")
        else:
            print("Perdiste 1 vida")

        still_playing = game_over(LIVES)

        if not still_playing:

            print("Perdiste tu última vida")
            time.sleep(1)
            print("FIN DEL JUEGO")
            LIVES = 0
            want_play = input("¿Quieres seguir jugando?\n[S/N]\n").upper().rstrip()
            if want_play == "N":
                print("¡Ojalá nos veamos pronto!")
                time.sleep(2)
                break
            if want_play == "S":
                continue

    print("FIN DEL JUEGO")


main()
