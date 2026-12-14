"""Elige al azar a una amistad para que pague la cuenta."""

import random
from time import sleep

def jugar_quien_paga(friends: list[str]) -> None:
    # Conservar la lista original mientras se eliminan personas durante el juego.
    friends = friends.copy()
    who_pays_message = "La persona que pagará es"

    while friends:
        if len(friends) == 1:
            print(f"¡Por supuesto, {friends[0]} tiene que pagar!")
            break

        # You can also pick an index with random.randint(0, len(friends) - 1).
        print("Personas en la mesa:")

        for i in range(len(friends)):
            print(f"{i + 1}- {friends[i]}")
        sleep(1)
        who_pays_name = random.choice(friends)
        print("Veamos quién paga la cuenta hoy.")
        print(f"{who_pays_message}: {who_pays_name}")
        playing = input("¿Quieres seguir jugando? [S/N]: ").rstrip().upper()
        # Volver a preguntar hasta recibir S o N.
        while playing not in ["S", "N"]:
            playing = input("¿Quieres seguir jugando? [S/N]: ").rstrip().upper()
        if playing == "N":
            print("¡Hasta la próxima!")
            break

        print(f"{who_pays_name} no pagará en la próxima ronda.")
        sleep(1)
        # Quitar a la persona elegida para que no vuelva a salir en la próxima ronda.
        friends.remove(who_pays_name)


amistades_estudio = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
amistades_trabajo = ["Sofia", "Lucas", "Valentina", "Martin"]

jugar_quien_paga(amistades_estudio)
