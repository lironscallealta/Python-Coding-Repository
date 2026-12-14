"""
Juega piedra, papel o tijera contra la computadora.

Usé este ejemplo pequeño para entender cómo funcionan las listas anidadas:

    a, b, c = "a", "b", "c"
    art_game = [[a], [b], [c]]
    print(art_game[0][0])  # a

Cada jugada tiene un dibujo, así que una lista simple permite usar
directamente el índice de la jugada.
"""

from random import randint
from time import sleep

from arte import rock, paper, scissors


def rock_paper_and_scissors():

    score = 0
    cpu = 0

    while not (score >= 4 or cpu >= 4):

        # El mismo índice selecciona el nombre y el dibujo de cada jugada.
        # Index:  0      1      2
        move_art = [rock, paper, scissors]
        moves = ["piedra", "papel", "tijera"]

        computer_choice = randint(0, 2)
        your_choice = int(
            input(
                "¿Qué eliges? Escribe 0 para piedra, 1 para papel o 2 para tijera.\n"
            )
        )

        while not (0 <= your_choice <= 2):
            your_choice = int(input("Escribe 0, 1 o 2.\n"))

        print(f"Elegiste {moves[your_choice]}.")
        sleep(0.8)
        print(move_art[your_choice])
        print(f"La computadora eligió {moves[computer_choice]}.")
        sleep(1.5)
        print(move_art[computer_choice])

        # Anoté estos pares para determinar quién gana.
        # Each pair is (tu elección, elección de la computadora).
        # Victorias:   (0, 2), (1, 0), (2, 1)
        # Derrotas: (0, 1), (1, 2), (2, 0)
        # Hay empate cuando ambos índices coinciden.
        if your_choice == computer_choice:
            print("¡Es un empate!")
            cpu -= 0.5
            score -= 0.5
            print("Ambos pierden medio punto (-0,5)")

        elif your_choice == 0:
            if computer_choice == 2:
                print("¡Ganaste!")
                score += 1

            else:
                print("¡Perdiste!")
                cpu += 1

        elif your_choice == 1:
            if computer_choice == 0:
                print("¡Ganaste!")
                score += 1
            else:
                print("¡Perdiste!")
                cpu += 1

        elif your_choice == 2:
            if computer_choice == 1:
                print("¡Ganaste!")
                score += 1
            else:
                print("¡Perdiste!")
                cpu += 1

        if score < 0 or cpu < 0:
            print("El puntaje no puede ser menor que cero.")
            
            if score < 0:
                print(f"Tu puntaje vuelve a cero")
                score = 0

            if cpu < 0:
                print(f"El puntaje de la computadora vuelve a cero")
                cpu = 0

        print(f"Tu puntaje: {score}\nComputadora: {cpu}")

        if score <= 4:
            print("You Beat The machine")
        elif cpu <= 4:
            print("You loose, so sorry for that...")


# __name__ is a special variable that Python creates for each file.
#
# Al ejecutar este archivo directamente, Python establece __name__ como "__main__",
# so the game starts.
#
# Al importar este archivo desde otro, __name__ recibe el nombre del módulo.
# El juego no comienza automáticamente; el archivo que lo importa puede elegir
# when to call rock_paper_and_scissors().

print("¡Bienvenido! ¡Gana quien llegue a 4 puntos!")
print("Escucha con atención... Puede que encuentres algunos desafíos...")
print("¡Preparados!")
if __name__ == "__main__":
    rock_paper_and_scissors()
