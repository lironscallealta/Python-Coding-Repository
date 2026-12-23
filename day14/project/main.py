from data import resources, MENU
import art

# to write emojis windows + .

# TODO: 1 print the report
# TODO: 2

# print(art.coffee_ASCII)


def type_of_coffes_menu() -> None:
    """asking your preference. Returning a print statement with flavours"""
    counter = 0
    print("What would you like?: ", end="")
    for name in MENU:
        print(end=name.capitalize())
        counter += 1

        if len(MENU) == counter:
            print(end="")
        else:
            print(end=", ")


def coffe_right(your_choice: str, choices: list) -> str:
    '''cheking in your choice amoung the options'''
    while your_choice not in choices:
        type_of_coffes_menu()
        your_choice = input(": ").lower().strip()
    return your_choice


coffe_flavours = list(MENU.keys())
type_of_coffes_menu()
coffe_choice = input(f":\n").lower().strip()
coffe_right(coffe_choice, coffe_flavours)
