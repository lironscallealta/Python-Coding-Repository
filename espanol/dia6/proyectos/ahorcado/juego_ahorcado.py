import random
from palabras_ahorcado import word_list
from arte_ahorcado import stages

# TODO-1: Usa la lista word_list del módulo palabras_ahorcado.py.

lives = 6

# TODO-3: - Importa el logo de arte_ahorcado.py e imprímelo al iniciar el juego.

chosen_word = random.choice(word_list)
print(f"(Palabra para depurar: {chosen_word})")

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print("Palabra por adivinar: " + placeholder)

game_over = False
correct_letters = []

while not game_over:

    # TODO-6: Informa al usuario cuántas vidas le quedan.
    print(f"**************************{lives} vidas restantes ***************************")

    guess = input("Adivina una letra: ").lower()
    while len(guess) > 1:
        guess = input(f"Lengh must be longer than\nAdivina una letra: ").lower()

    # TODO-4: Si el usuario repite una letra, muéstrala e indícaselo.

    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
            print(f"¡Adivinaste la letra {letter}!\n¡Sigue así!")
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print("Palabra por adivinar: " + display)

# TODO-5: Si la letra no está en chosen_word, informa cuál fue incorrecta.
# Ejemplo: Adivinaste d; esa letra no está. Pierdes una vida.

    if guess not in chosen_word:
        lives -= 1
        print(f"La letra {guess} no está en la palabra.")

        if lives == 0:
            game_over = True

            # TODO-7: Muestra la palabra que el usuario debía adivinar.
            print(f"***********************PERDISTE**********************")
            print(f"***************La palabra era {chosen_word}************")

    if "_" not in display:
        game_over = True
        print("****************************¡GANASTE!****************************")

    # TODO-2: Usa la lista stages del módulo arte_ahorcado.py.
    print(stages[lives])
