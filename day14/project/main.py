from data import resources, MENU
import art

# to write emojis windows + .

# TODO: 1 print the report
# TODO: 2

# print(art.coffee_ASCII)


def type_of_coffees_menu() -> None:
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


def coffee_right(your_choice: str, choices: list) -> str:
    """cheking in your choice amoung the options"""
    while your_choice not in choices:
        type_of_coffees_menu()
        your_choice = input(": ").lower().strip()
    return your_choice


def report() -> None:
    for resource in resources:
        amount = resources[resource]
        unit = "ml"
        print(f"{resource}: {amount}", end = "")
        if amount == "coffee":
            unit = "g"
            print(f"{unit}")
        else:
            print(f"{unit}")


coffe_flavours = list(MENU.keys())
type_of_coffees_menu()
coffee_choice = input(f":\n").lower().strip()
coffee_right(coffee_choice, coffe_flavours)
report()
