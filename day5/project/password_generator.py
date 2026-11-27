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
import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

number_input = int(input("number: "))
print( number_input % len(numbers) )


print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))





#Easy Version
password = ""

for letter in range(nr_letters) :
    password += letters[letter]

for symbol in range(nr_symbols):
    password += symbols[symbol]

for number in range(nr_numbers):
    password += numbers[number]
print(f"lenght password: {len(password)} password: {password}")

#changing password to random

password = list(password)
new_password = []

while True:
    randomness = random.choice(password)
    if randomness not in new_password:
        new_password += randomness
    if len(new_password) == len(password):
        break
print(f"lenght password: {len(new_password)} new password: {new_password}")

new_password_string =""
for letter in new_password:
    new_password_string += letter
print(f"This is the new password: {new_password_string}")

#Hard version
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
print(f"lenght password: {len(hard_password)} password: {hard_password}")

