from data import resources, MENU
import art

# to write emojis windows + .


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
    "show resources available"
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
    exit = False
    get_out = input("Do you want to close program?: y/n").lower().strip()
    while not get_out in ["y","n"] :
            get_out = input("Do you want to close program?: y/n").lower().strip()
            if get_out == "y":
                exit = True
    return exit
    

def modes_settings():
    pass



def modes():
    working_out = True    
    while working_out:
        print("Choose one:")
        print(f"1- Menu")
        print(f"2- Settings")
        option = input("choose one: ")
        match option:
            case "1":
                cofee_software()
            case "2":
                print()
            case _:
                print()
                
        


    

def cofee_software():
    coffe_flavours = list(MENU.keys())
    print(art.coffee_ASCII)
    type_of_coffees_menu()
    coffee_choice = input(f":\n").lower().strip()
    coffee_right(coffee_choice, coffe_flavours)
    report()
