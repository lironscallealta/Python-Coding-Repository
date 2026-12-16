import random

stages = [
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
    """
  +---+
  |   |
      |
      |
      |
      |
=========
""",
]
word_list = ["aardvark", "baboon", "camel"]

# TODO-1: - Crea una variable lives para contar las vidas restantes.
#  Asigna 6 a lives.

chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letters = []
lives = 6

while not game_over:
    guess = input("Adivina una letra: ").lower()

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)

    # TODO-2: - Si guess no aparece en chosen_word, resta 1 a lives.
    #  Si lives llega a 0, el juego debe detenerse e imprimir «Perdiste».
    

    if "_" not in display:
        game_over = True
        print("¡Ganaste!")
    elif guess not in chosen_word:
        lives -= 1

# TODO-3: Imprime el dibujo ASCII de stages.
# Muestra la etapa que corresponde a las vidas restantes.
    if not lives:
        print("Perdiste.")
        game_over = True
        continue

        
    print(f"Vidas restantes: {lives}")
    print(stages[lives])
