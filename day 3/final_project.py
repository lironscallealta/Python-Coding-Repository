print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')

"""
def check(correct_decision: str, question_number: int) -> str:
    if question_number == 1:
    while correct_decision not in ["left", "right"] and question_number != 1:
        correct_decision = input("must be 'left' or 'right: ").lower().rstrip()

    return correct_decision
"""


def question_to_go(which_question: int) -> bool:

    match which_question:
        case 1:
            print(f"You're at a cross road. Where do you want to go?")
            left_or_right = input("Type 'left' or 'right:\n").lower().rstrip()
            while left_or_right not in ["left", "right"]:
                left_or_right = input("It must be 'left' or 'right:\n").lower().rstrip()
            if left_or_right == "left":

                return True
            else:
                print("Fall into a hole.Game Over.")
                return False
        case 2:
            print(
                "You've come to a lake. There is an island in the middle of the lake."
            )
            swim_or_wait = (
                input("Type 'wait' to wait for a boat. Type 'swim' to swim across\n")
                .lower()
                .rstrip()
            )
            while swim_or_wait not in ["swim", "wait"]:
                swim_or_wait = input("It must be 'swim' or 'wait':\n").lower().rstrip()
            if swim_or_wait == "wait":

                return True
            else:
                print("You were Attacked by trout. Game Over.")
                return False

        case 3:
            print("You arrive at the island unharmed. There is a house with 3 doors")
            which_door = (
                input("One red, one yellow and one blue. Which colour do you choose?\n")
                .lower()
                .rstrip()
            )

            if which_door == "yellow":
                print("you win")
                return True
            elif which_door == "red":
                print("Burned  by fire")
                return False
            elif which_door == "blue":
                print("Eaten by beast")
                return False
            else:
                return False

        case _:
            return False


question_n = 0

print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

question_n += 1
going_forward = question_to_go(question_n)
if going_forward == True:
    question_n += 1
    going_forward = question_to_go(question_n)
    if going_forward == True:
        question_n += 1
        going_forward = question_to_go(question_n)
        if going_forward == True:
            question_n += 1
if going_forward == False:
    print("Game Over")
else:
    print("you are the best!")
