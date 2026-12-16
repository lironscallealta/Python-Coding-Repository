"""
Love Calculator

This is a difficult challenge!

Write a function called calculate_love_score() that checks the compatibility
between two names.

Instructions:
1. Count how many times the letters in TRUE appear in both names.
2. Count how many times the letters in LOVE appear in both names.
3. Combine the two counts to create a two-digit score and print it.

Example:
name1 = "Angela Yu"
name2 = "Jack Bauer"

The letters in TRUE appear 5 times in total.
The letters in LOVE appear 3 times in total.
Love Score = 53

Example function call:
calculate_love_score("Kanye West", "Kim Kardashian")

Expected output:
42

Udemy coding exercises do not provide a console, so do not use input().
Test the function by calling it with names written directly in your code.
"""

def calculate_love_score(name1: str, name2: str) -> None:
    word_true = "TRUE"
    word_love = "LOVE"
    score_true = 0
    score_love = 0

    for letter in word_true: #TRUE
        for letter_name in name1.upper().strip(): #ANGELA
            if letter_name == letter:
                score_true +=1

    for letter in word_true: #TRUE
        for letter_name in name2.upper().strip(): #JACK
            if letter_name == letter:
                score_true +=1

    for letter in word_love: #LOVE
        for letter_name in name1.upper().strip(): #ANGELA
            if letter_name == letter:
                score_love +=1


    for letter in word_love: #LOVE
        for letter_name in  name2.upper().strip(): #JACK
            if letter_name == letter:
                score_love +=1




    result = f"{score_true}{score_love}"
    result = int(result)
    print(result)

    


# Test the function with hard-coded names.
calculate_love_score("Angela Yu", "Jack Bauer")