import random

word_list = ["aardvark", "baboon", "camel"]

chosen_word = random.choice(word_list)
print(chosen_word)

placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "_"
print(placeholder)

# TODO-1: - Use a while loop to let the user guess again.
# TODO-2: Change the for loop so that you keep the previous correct letters in display.


guessed_words = ""
game_over = False

while not game_over:
    
    display = ""
    guess = input("Guess a letter: ").lower()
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

print("you win")
