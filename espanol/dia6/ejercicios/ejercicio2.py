from random import choice as word_user

word_list = ["aardvark", "baboon", "camel"]

chosen_word = word_user(word_list)
print(chosen_word)

# TODO-1: Crea una cadena placeholder con la 
# misma cantidad de espacios que letras tiene chosen_word

guess = input("Adivina una letra: ").lower()
lenght_word = len(chosen_word)
place_holder = "_" * lenght_word

# TODO-2: Crea una cadena display que coloque 
# la letra adivinada en las posiciones correctas y _ en las demás.

display = ""

for letter in chosen_word:
    if letter == guess:
        display += letter
        
    else:
        display += "_"

print(display)



