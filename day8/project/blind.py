"""
The goal is to build a blind auction program.

Demo:
https://appbrewery.github.io/python-day9-demo/

Clearing the Output:
One easy way to clear the output is to print many blank lines.
For example, this prints 20 new lines:

print("\\n" * 20)

Functionality:
- Each person enters their name and bid.
- The program asks if there are other people who need to bid.
  If so, it clears the output and asks for the next name and bid.
- Each person's name and bid are saved in a dictionary.
- Once everyone has placed a bid, the program finds and prints
  the person with the highest bid.
"""

import art

print(art.logo)

# TODO-1: Ask the user for input


def user_format() -> list:

    name_user = input("What is your name?: ").capitalize()
    while not name_user.isalpha() or name_user.isspace():
        print(f"Something went wrong please write your name correctly")
        name_user = input("What is your name?: ").capitalize()

    surname_user = input("What is your surname?: ").capitalize()
    while not surname_user.isalpha() or surname_user.isspace():
        print(f"Something went wrong please write your name correctly")
        surname_user = input("What is your surnema?: ").capitalize()

    user = [name_user, surname_user]
    return user


user = user_format()
name = user[0]
surname = user[1]
user_last_word = name[-1]
full_name_str = f"{name} {surname}"

if user_last_word in ["a"]:
    wellcome_man = f"Wellcome Ms. {name}"
    print(wellcome_man)
else:
    wellcome_woman = f"Wellcome Mr. {name}"
    print(wellcome_woman)


# TODO-2: Save data into dictionary {name: price}


def bid() -> int:
    your_bid = input("What is your bid?: $")
    while not your_bid.isdigit():  # False (cambia True), #False
        your_bid = input("please write correctly\nWhat is your bid?: $")

    print(f"You bid ${your_bid}")
    return int(your_bid)


your_bid = bid()

# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary
