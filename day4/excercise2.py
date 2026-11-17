"""
Love Calculator

1. Count how many times the letters in TRUE appear in both names.
2. Count how many times the letters in LOVE appear in both names.
3. Combine the two counts to get the final score.
"""

def format_name(name: str) -> str:
    return name.upper().strip().replace(" ", "")


first_name_man = "Angela Yu"
second_name_woman = "Jack Bauer"


def calculate_love_score(name1: str, name2: str) -> int:
    both_names = format_name(name1) + format_name(name2)
    first_word = "TRUE"
    second_word = "LOVE"

    true_count = 0
    love_count = 0

    for letter in both_names:
        if letter in first_word:
            true_count += 1

        if letter in second_word:
            love_count += 1

    if true_count >= 3 and love_count >= 3:
        print("You've got good chemistry!")
    elif true_count >= 3:
        print("Lots of TRUE and a little LOVE!")
    elif love_count >= 3:
        print("Lots of LOVE and a little TRUE!")
    else:
        print("There's just a little spark.")

    return int(str(true_count) + str(love_count))
    


checking_love = calculate_love_score(first_name_man, second_name_woman)
print(f"Your score is: {checking_love}")