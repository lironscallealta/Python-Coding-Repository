"""
Love Calculator
This is a difficult challenge!

You are going to write a function called calculate_love_score() that tests the compatibility between two names.
To work out the love score between two people:

1. Take both people's names and check for the number of times the letters in
the word TRUE occurs.

2. Then check for the number of times the letters in the word LOVE occurs.

3. Then combine these numbers to make a 2 digit number and print it out.

WORD TRUE AND LOVE
"""


# Format
def format_name(name: str) -> str:
    return name.upper().strip().replace(" ", "")


# Varibales
first_name_man = "Angela Yu"
second_name_woman = "Jack Bauer"
first_word = "TRUE"
second_word = "LOVE"


def calculate_love_score(name1: str, name2: str) -> int:
    name1 = format_name(name1)
    name2 = format_name(name2)
    love_score = 0

    for letter in name1:

        for x in first_word:

            if letter == x:
                love_score += 1

    for letter in name2:

        for x in first_word:

            if letter == x:
                love_score += 1

    true_score = 0

    for letter in name1:

        for i in second_word:

            if letter == i:
                true_score += 1

    for letter in name2:

        for i in second_word:

            if letter == i:
                true_score += 1
    score = f"{love_score}{true_score}"
    return int(score)


checking_love = calculate_love_score(first_name_man, second_name_woman)
print(f"Your score is: {checking_love}")
