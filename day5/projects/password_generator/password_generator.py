# DAY 5: PASSWORD GENERATOR
# Read the numbered sections to follow both versions step by step.
# The original challenge instructions and logic are preserved.

'''
Easy Version
Generate the password in sequence. Letters, then symbols, then numbers. If the user wants
4 letters 2 symbols and 3 numbers then the password might look like this:
fgdx$*924
You can see that all the letters are together.
 All the symbols are together and all the numbers follow each other as well. Try to solve this problem first.
'''

'''
Hard Version
When you've completed the easy version, you're ready to tackle the hard version. 
In the advanced version of this project the final password does not follow a pattern. So the example above might look like this:
x$d24g*f9
And every time you generate a password, the positions of the symbols, numbers, and letters are different. 
This will make the password more difficult for hackers to crack.
The essential skill of a good programmer is using Google to find what you need. 
Your brain is for thinking, not memorising functions! You will need to Google to solve this project on the hard level. If you get stuck, check the hint below for what to Google.
'''
# 1. TOOLS AND AVAILABLE CHARACTERS
# random.choice() picks an item; random.shuffle() shuffles a list.
import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

# 2. MODULO OPERATOR (%) EXPERIMENT
# This first input is a separate experiment, unrelated to password length.
# Since numbers has 10 items, this prints the remainder after division by 10.
number_input = int(input("number: "))
print(number_input % len(numbers))

# 3. ASK FOR THE CHARACTER COUNTS
# input() returns text and int() converts it to an integer.
# Both versions below use the same counts.
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# 4. EASY VERSION: BUILD THE PASSWORD IN ORDER
# These loops take the first characters from each list without random selection.
# For example, 4 letters + 2 symbols + 3 numbers produces abcd!#012.
# Each count must fit within its list to avoid an IndexError.
password = ""

for letter in range(nr_letters):
    password += letters[letter]

for symbol in range(nr_symbols):
    password += symbols[symbol]

for number in range(nr_numbers):
    password += numbers[number]
print(f"lenght password: {len(password)} password: {password}")

# 5. SHUFFLE THE EASY VERSION'S CHARACTERS
# list(password) converts the string into a list of characters.
# Pick characters until all are included, without duplicates in new_password.
# This approach depends on the original characters being distinct.
# If every count is zero, random.choice() receives an empty list.

password = list(password)
new_password = []

while True:
    randomness = random.choice(password)
    if randomness not in new_password:
        new_password += randomness
    if len(new_password) == len(password):
        break
print(f"lenght password: {len(new_password)} new password: {new_password}")

# 6. CONVERT THE LIST BACK TO A STRING
# Concatenate each character to display a password without brackets.
new_password_string = ""
for letter in new_password:
    new_password_string += letter
print(f"This is the new password: {new_password_string}")

# 7. HARD VERSION: PICK NEW RANDOM CHARACTERS
# These loops check password (the easy version's list),
# rather than hard_password, so the new password can contain duplicates.
# If the easy version used an entire category (52 letters, 9 symbols, or 10 digits),
# that category's while loop cannot find a different character and never ends.
hard_password = ""

for letter in range(nr_letters):
    while True:
        letter_random = random.choice(letters)
        if letter_random not in password:
            hard_password += letter_random
            break

for symbol in range(nr_symbols):
    while True:
        symbol_random = random.choice(symbols)
        if symbol_random not in password:
            hard_password += symbol_random
            break

for number in range(nr_numbers):
    while True:
        number_random = random.choice(numbers)
        if number_random not in password:
            hard_password += number_random
            break

print(f"lenght hard password: {len(hard_password)} hard password: {hard_password}")
# 8. SHUFFLE THE HARD VERSION
# shuffle() changes the order of the existing list.
# The final output is a list; it is not joined back into a string here.
hard_password = list(hard_password)
print(hard_password)
random.shuffle(hard_password)
print(f"new order: {hard_password}")

