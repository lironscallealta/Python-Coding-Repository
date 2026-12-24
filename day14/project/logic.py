from data import resources, MENU
from time import sleep
import art

machine_is_off = False
machine_money = 0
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
    should_exit = False
    exit_choice = ""
    while not exit_choice in ["y", "n"]:
        exit_choice = input("Do you want to close program?: y/n: ").lower().strip()
        if exit_choice == "y":
            should_exit = True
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
            return should_exit

    return should_exit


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


def updating_resources(coffee_selection: str) -> bool:
    """sustracting amount ingredientes from dict[resources]. Updating dict of resources"""
    order_ingredients = list(MENU[coffee_selection]["ingredients"].keys())
    # print(resources) # for debugging
    needs_refill = False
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
            needs_refill = True
    if not needs_refill:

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
    global machine_money
    total = 0.0
    coin_values = {"quarters": 0.25, "dimes": 0.10, "nickles": 0.05, "pennies": 0.01}
    cost = MENU[coffee]["cost"]
    index = 0
    print(f"Insert Coins")
    try:
        for i in coin_values:

            print(f"\n{coffee.capitalize()} = ${cost}")
            print(f"(${cost - total:.2f}) money you need to buy\n")
            coin_count = int(input(f"how many quarters?({coin_values[i]}): "))
            total += coin_values[i] * coin_count
            print(
                f"You insert ${coin_count * coin_values[i]:.2f}\nTotal= ${total:.2f}\n"
            )
            payment_result = shoping_succesful(
                user_coins_total=total, cost_product=cost, coffee_product=coffee
            )
            if payment_result:
                machine_money += payment_result
                break

            index += 1
            if total < cost and len(coin_values) == index:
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


def coffee_software() -> None:
    coffee_flavors = list(MENU.keys())

    type_of_coffees_menu()
    coffee = input(f":\n").lower().strip()
    coffee_choice = coffee_right(coffee, coffee_flavors)
    needs_refill = updating_resources(coffee_choice)
    if needs_refill:
        print(f"Machine need to refill")
    else:
        amount_coins(coffee_choice)


def modes_settings() -> None:
    global machine_is_off
    print(f"\n1- custom recipe")
    print(f"2- Exit")
    print(f"3- Restart machine")
    print(f"4- Developer settings: resources, refill\n")
    print(f"Press any botton to come back")
    option = input("")
    match option:
        case "0":
            report(money_machine=machine_money)
        case "1":
            print("changing ingredients")
        case "2":
            machine_is_off = exit_program()
            print(f"\nturning off: {machine_is_off}\n")
        case "3":
            restart_machine()
        case "4":
            print(f"To view resources machine press 0:")
            print(f"Refill machine press 41:")
        case "41":
            refill()
        case _:
            print("Going back")

def main() -> None:

    print(art.coffee_ASCII)
    while not machine_is_off:

        print(f"\n1- Menu")
        print(f"2- Settings")
        print("Choose one by pressing or writting depending on your device:")
        option = input()
        match option:
            case "0":
                report(money_machine=machine_money)
            case "1":
                coffee_software()
            case "2":
                modes_settings()
            case "41":
                refill()
            case _:
                print("You must press or write 1 or 2")

    print("Finishing")
