from random import choice as word_user

word_list = ["aardvark", "baboon", "camel"]

chosen_word = word_user(word_list)
print(chosen_word)

# TODO-1: Create a "placeholder" with the 
# same number of blanks as the chosen_word

guess = input("Guess a letter: ").lower()
lenght_word = len(chosen_word)
place_holder = "_" * lenght_word

# TODO-2: Create a "display" that puts 
# the guess letter in the right positions and _ in the rest of the string.

display = ""

for letter in chosen_word:
    if letter == guess:
        display += letter
        
    else:
        display += "_"

print(display)



