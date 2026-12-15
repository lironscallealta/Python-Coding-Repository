from random import choice as anyword

word_list = ["aardvark", "baboon", "camel"]

# TODO-1 - Randomly choose a word from the word_list and assign it to a variable called chosen_word. Then print it.

# TODO-2 - Ask the user to guess a letter and assign their answer to a variable called guess. Make guess lowercase.

# TODO-3 - Check if the letter the user guessed (guess) is one of the letters in the chosen_word. Print "Right" if it
#  is, "Wrong" if it's not.

chosen_word = anyword(word_list)

guess = input("Guess a letter: ").lower()

while len(guess) != 1:
    guess = input("Guess a letter: ").lower()

for letter in chosen_word:
    if guess == letter:
        print("right")
    else:
        print("wrong")
