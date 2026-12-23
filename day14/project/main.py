from data import resources, MENU
import art  # NOTE: to write emojis windows + .
from time import sleep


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
    "show resources available information"
    for resource in resources:
        amount = resources[resource]
        unit = "ml"
        print(f"{resource}: {amount}", end="")
        if resource == "coffee":
            unit = "g"
            print(f"{unit}.")
        else:
            print(f"{unit}.")


def exit():
    """Turn off the coffee machine by writting y or n. Return a bool"""
    exit = False
    get_out = input("Do you want to close program?: y/n").lower().strip()
    while not get_out in ["y", "n"]:
        get_out = input("Do you want to close program?: y/n").lower().strip()
        if get_out == "y":
            exit = True
    return exit


def modes_settings() -> None:
    print(f"1- custom recipe")
    print(f"2- exit")
    print(f"3- restart machine")
    option = input("")
    match option:
        case "1":
            print("changing ingredients")
        case "2":
            exit()
        case "3":
            restart_machine()
            

def restart_machine() -> None:
    sleep(0.2)
    print("Restart")
    sleep(0.5)
    print(".", end="")
    sleep(0.5)
    print(" .", end="")
    sleep(1.0)
    print("  .", end="")
    sleep(0.8)
    print("I hope see you soon here...")
    modes()

def modes() -> None:
    working_out = True
    print(art.coffee_ASCII)
    while working_out:
        print("Choose one by pressing or writting depending on your device:")
        print(f"1- Menu")
        print(f"2- Settings")
        option = input("")
        match option:
            case "1":
                cofee_software()
            case "2":
                modes_settings()    
            case _:
                print("You must press or write 1 or 2")


def cofee_software() -> None:
    coffe_flavours = list(MENU.keys())

    type_of_coffees_menu()
    coffee_choice = input(f":\n").lower().strip()
    coffee_right(coffee_choice, coffe_flavours)
    report()


modes()
