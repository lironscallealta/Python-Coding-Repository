from random import choice as anyword

word_list = ["aardvark", "baboon", "camel"]

# TODO-1 - Elige una palabra de word_list, guárdala en chosen_word e imprímela.

chosen_word = anyword(word_list)

print(chosen_word)

# TODO-2 - Pide una letra, guárdala en guess y conviértela a minúscula.

guess = input("Adivina una letra: ").lower()

while len(guess) != 1:
    guess = input("Adivina una letra: ").lower()

# TODO-3 - Comprueba si guess aparece en chosen_word. Imprime «Correcto» si aparece y «Incorrecto» si no.

for letter in chosen_word:
    if guess == letter:
        print("Correcto")
    else:
        print("Incorrecto")
