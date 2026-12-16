import random

word_list = ["aardvark", "baboon", "camel"]

chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

# TODO-1: - Usa un ciclo while para permitir nuevos intentos.
# TODO-2: Modifica el ciclo for para conservar en display las letras acertadas.


guessed_words = ""
game_over = False

while not game_over:
    
    display = ""
    guess = input("Adivina una letra: ").lower()
    for letter in chosen_word:

        if letter in guessed_words:
            display += letter

        elif letter == guess:
            display += letter
            guessed_words += letter

        else:
            display += "_"

    print(display)

    if display == chosen_word:
        game_over = True

print("¡Ganaste!")
