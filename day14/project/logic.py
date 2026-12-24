from data import resources, MENU
from time import sleep
import art

OFF_ = False
MONEY_MACHINE = 0
# NOTE: to write emojis windows + .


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


def report(money_machine: float) -> None:
    "show resources available information"

    for resource in resources:
        amount = resources[resource]
        unit = "ml"
        print(f"{resource.capitalize()}: {amount}", end="")
        if resource == "coffee":
            unit = "g"
            print(f"{unit}.")
        else:
            print(f"{unit}.")
    print(f"Money: ${money_machine:.2f}.")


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
    print(f"2- Exit")
    print(f"3- Restart machine")
    print(f"4- Developer settings: resources, refill\n")
    print(f"Press any botton to come back")
    option = input("")
    match option:
        case "0":
            report(money_machine=MONEY_MACHINE)
        case "1":
            print("changing ingredients")
        case "2":
            OFF_ = exit_program()
            print(f"\nturning off: {OFF_}\n")
        case "3":
            restart_machine()
        case "4":
            print(f"To view resources machine press 0:")
            print(f"Refill machine press 41:")
        case "41":
            refill()
        case _:
            print("Going back")
        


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
    return main()


def coffee_software() -> None:
    coffe_flavours_list = list(MENU.keys())

    type_of_coffees_menu()
    coffee = input(f":\n").lower().strip()
    coffee_choice = coffee_right(coffee, coffe_flavours_list)
    refill_or_not = updating_resources(coffee_choice)
    if refill_or_not:
        print(f"Machine need to refill")
    else:
        amount_coins(coffee_choice)


def updating_resources(coffee_selection: str) -> bool:
    """sustracting amount ingredientes from dict[resources]. Updating dict of resources"""
    order_ingredients = list(MENU[coffee_selection]["ingredients"].keys())
    # print(resources) # for debugging
    Needed_fill = False
    for index in range(len(order_ingredients)):

        ingredient = order_ingredients[index]
        # print(f"{ingredient} - {resources[ingredient]} - {MENU[coffee_selection]["ingredients"][ingredient]} ") # for debugging
        if (
            resources[ingredient] - MENU[coffee_selection]["ingredients"][ingredient]
        ) < 0:
            print(
                f"run out of: {ingredient}: {MENU[coffee_selection]["ingredients"][ingredient]}"
            )
            sleep(0.5)
            print(
                f"Add {abs(resources[ingredient] - MENU[coffee_selection]["ingredients"][ingredient])} of {ingredient} to get started"
            )
            sleep(0.5)
            Needed_fill = True
    if not Needed_fill:

        for index in range(len(order_ingredients)):
            ingredient = order_ingredients[index]
            resources[ingredient] = (
                resources[ingredient]
                - MENU[coffee_selection]["ingredients"][ingredient]
            )
            return False

    return True
    # print(resources) # for debugging


def shoping_succesful(
    user_coins_total: float, cost_product: float, coffee_product: str
) -> float:
    """check if trasaction is succesful"""

    if user_coins_total >= cost_product:

        if user_coins_total > cost_product:
            sleep(0.5)
            print(f"Take your change {abs(cost_product - user_coins_total):.2f}")
        sleep(0.2)
        print(f"delivering {coffee_product}")
        sleep(0.5)
        print("wait few seconds")
        sleep(0.5)
        print(".", end="")
        sleep(1.0)
        print("  .", end="")
        sleep(1.0)
        print("   .")
        sleep(0.8)
        print(f"There is you {coffee_product}! Enjoy")
        sleep(0.8)
        return cost_product
    else:
        return 0


def amount_coins(coffee: str) -> None:
    """count coints from user and make refund just in case"""

    global MONEY_MACHINE
    total = 0.0
    money_amounts = {"quarters": 0.25, "dimes": 0.10, "nickles": 0.05, "pennies": 0.01}
    cost = MENU[coffee]["cost"]
    index = 0
    print(f"Insert Coins")

    try:
        for i in money_amounts:

            print(f"\n{coffee.capitalize()} = ${cost}")
            print(f"(${cost - total:.2f}) money you need to buy\n")
            amount_quarters = int(input(f"how many quarters?({money_amounts[i]}): "))
            total += money_amounts[i] * amount_quarters
            print(
                f"You insert ${amount_quarters * money_amounts[i]:.2f}\nTotal= ${total:.2f}\n"
            )
            buy_succesful = shoping_succesful(
                user_coins_total=total, cost_product=cost, coffee_product=coffee
            )
            if buy_succesful:
                MONEY_MACHINE += buy_succesful
                break

            index += 1
            if total < cost and len(money_amounts) == index:
                print(f"Sorry that's not enough money. Money refunded {total:.2f}.")

    except ValueError:
        print("Please enter a whole number for each coin type.")
        return amount_coins(coffee)


def refill():
    fill_amount = 500
    for i in resources:
        unit = "ml"        
        resources[i] += fill_amount       
        if i == "coffee":
            unit = "g"
        print(f"Refilled the machine with {fill_amount} {unit} of {i}")
        sleep(1.3)
        print(f"{i}: {resources[i]} {unit}.")
        sleep(0.7)

# print(f"{unit}.")            


def main() -> None:

    print(art.coffee_ASCII)
    while not OFF_:

        print(f"\n1- Menu")
        print(f"2- Settings")
        print("Choose one by pressing or writting depending on your device:")
        option = input()
        match option:
            case "0":
                report(money_machine=MONEY_MACHINE)
            case "1":
                coffee_software()
            case "2":
                modes_settings()
            case "41":
                refill()
            case _:
                print("You must press or write 1 or 2")

    print("Finishing")
