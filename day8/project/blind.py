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
from functionality import bid, user_format

print(art.logo)

# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary




should_continue = True

while should_continue:

    user = user_format()
    name = user["name"]
    surname = user["surname"]
    user_last_word = name["last word"]
    full_name_str = name["full name"]
    sex = name["mr or ms"]
    should_continue = False
    bid_amount = bid()
    information = {}
    information[full_name_str] = bid_amount

    print(f"Wellcome {sex}. {surname}")

    go_on = input("Are there any other bidders? Type 'yes or 'no'.").upper().strip()

    while not go_on in ["YES", "NO"]:
        go_on = input("Are there any other bidders? Type 'yes or 'no'.").upper().strip()
        if go_on == "NO":
            should_continue = False
