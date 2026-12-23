from data import resources, MENU
import art  # NOTE: to write emojis windows + .
from time import sleep

OFF_ = False


def type_of_coffees_menu() -> None:
    """asking your preference. Returning a print statement with flavours and costs"""
    counter = 0
    print("What would you like?: ", end="")
    for name in MENU:
        print(end=f"{name.capitalize()} ${MENU[name]["cost"]}")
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


def exit_program() -> bool:
    """Turn off the coffee machine by writting y or n. Return a bool"""
    off_program = False
    get_out = ""
    while not get_out in ["y", "n"]:
        get_out = input("Do you want to close program?: y/n: ").lower().strip()
        if get_out == "y":
            off_program = True
            sleep(0.2)
            print("Shooting Down")
            sleep(0.5)
            print(".", end="")
            sleep(0.5)
            print(" .", end="")
            sleep(1.0)
            print("  .", end="")
            sleep(0.8)
            print("I hope see you soon here...")
            return off_program

    return off_program


def modes_settings() -> None:
    global OFF_
    print(f"\n1- custom recipe")
    print(f"2- exit")
    print(f"3- restart machine")
    print(f"4- Developer settings\n")
    option = input("")
    match option:
        case "0":
            report()
        case "1":
            print("changing ingredients")
        case "2":
            OFF_ = exit_program()
            print(f"\nturning off: {OFF_}\n")
            print("Finishing")
        case "3":
            restart_machine()
        case "4":
            print(f"To view resources machine press 0:")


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
    print("Reestarting machine")
    return modes()


def modes() -> None:

    print(art.coffee_ASCII)
    while not OFF_:

        print(f"\n1- Menu")
        print(f"2- Settings\n")
        print("Choose one by pressing or writting depending on your device:")
        option = input()
        match option:
            case "0":
                report()
            case "1":
                coffee_software()
            case "2":
                modes_settings()
            case _:
                print("You must press or write 1 or 2")


def coffee_software() -> None:
    coffe_flavours_list = list(MENU.keys())

    type_of_coffees_menu()
    coffee = input(f":\n").lower().strip()
    coffee_choice = coffee_right(coffee, coffe_flavours_list)
    updating_resources(coffee_choice)
    spent_user = amount_coins(coffee_choice)
    print(spent_user, "HOHOHOHOOHOH")


def updating_resources(coffee_selection: str) -> None:
    """sustracting amount ingredientes from dict[resources]. Updating dict of resources"""
    order_ingredients = list(MENU[coffee_selection]["ingredients"].keys())
    # print(resources) # for debugging

    for index in range(len(order_ingredients)):

        ingredient = order_ingredients[index]

        # print(f"{ingredient} - {resources[ingredient]} - {MENU[coffee_selection]["ingredients"][ingredient]} ") # for debugging

        resources[ingredient] = (
            resources[ingredient] - MENU[coffee_selection]["ingredients"][ingredient]
        )
        index += 1

    # print(resources) # for debugging


def amount_coins(coffee: str) -> float:

    total = 0
    money_amounts = {"quarters": 0.25, "dimes": 0.10, "nickles": 0.05, "pennies": 0.01}
    cost = MENU[coffee]["cost"]

    try:
        #quarters
        amount_quarters = int(input(f"how many quarters?({money_amounts['quarters']}): "))
        total += money_amounts[f"quarters"] * amount_quarters
        print(f"You insert ${amount_quarters * money_amounts['quarters']}\nTotal= ${total}\n${cost - total} money left\n")
        #dimes
        amount_dimes = int(input(f"How many dimes?({money_amounts['dimes']}): "))
        total += money_amounts[f"dimes"] * amount_dimes
        print(f"You insert ${amount_dimes * money_amounts['quarters']}\nTotal= ${total}\n${cost - total} money left\n")
        #nickles
        amount_nickles = int(input(f"How many nickles?({money_amounts['nickles']}): "))
        total += money_amounts[f"nickles"] * amount_nickles
        print(f"You insert ${amount_nickles * money_amounts['quarters']}\nTotal= ${total}\n${cost - total} money left\n")
        #pennies
        amount_pennies = int(input(f"How many pennies?({money_amounts['pennies']}): "))
        total += money_amounts[f"pennies"] * amount_pennies
        print(f"You insert ${amount_pennies * money_amounts['quarters']}\nTotal= ${total}\n${cost - total} money left\n")
        #format and results
        total_format = float(f"{total:.2f}")
        print(total_format)
        return total_format

    except ValueError:
        print("Please enter a whole number for each coin type.")
        return amount_coins(coffee)


modes()

# Sorry that's not enough money. Money refunded.
