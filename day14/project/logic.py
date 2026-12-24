from data import resources, MENU
from time import sleep
import art

machine_is_off = False
machine_money = 0
# NOTE: to write emojis windows + .


def show_coffee_menu() -> None:
    """Display the available coffees and their prices."""
    counter = 0
    print("What would you like?: ", end="")
    for name in MENU:
        print(end=f"{name.capitalize()} ${MENU[name]["cost"]}")
        counter += 1

        if len(MENU) == counter:
            print(end="")
        else:
            print(end=", ")


def get_valid_coffee(your_choice: str, choices: list) -> str:
    """Ask for a coffee until the selection is valid."""
    while your_choice not in choices:
        show_coffee_menu()
        your_choice = input(": ").lower().strip()
    return your_choice


def report(current_money: float) -> None:
    """Display the remaining resources and machine balance."""

    for resource in resources:
        amount = resources[resource]
        unit = "ml"
        print(f"{resource.capitalize()}: {amount}", end="")
        if resource == "coffee":
            unit = "g"
            print(f"{unit}.")
        else:
            print(f"{unit}.")
    print(f"Money: ${current_money:.2f}.")


def exit_program() -> bool:
    """Ask whether to shut down the machine."""
    should_exit = False
    exit_choice = ""
    while not exit_choice in ["y", "n"]:
        exit_choice = input("Do you want to close program?: y/n: ").lower().strip()
        if exit_choice == "y":
            should_exit = True
            sleep(0.2)
            print("Shutting down")
            sleep(0.5)
            print(".", end="")
            sleep(0.5)
            print(" .", end="")
            sleep(1.0)
            print("  .", end="")
            sleep(0.8)
            print("I hope to see you again soon...")
            return should_exit

    return should_exit


def restart_machine() -> None:
    """Display the restart message and open the main menu again."""
    sleep(0.2)
    print("Restart")
    sleep(0.5)
    print(".", end="")
    sleep(0.5)
    print(" .", end="")
    sleep(1.0)
    print("  .", end="")
    sleep(0.8)
    print("Restarting the machine")
    return main()


def has_enough_resources(coffee_choice: str) -> bool:
    """Check the ingredients without changing the machine's resources."""
    order_ingredients = list(MENU[coffee_choice]["ingredients"].keys())
    needs_refill = False

    for index in range(len(order_ingredients)):
        ingredient = order_ingredients[index]
        required_amount = MENU[coffee_choice]["ingredients"][ingredient]

        if resources[ingredient] < required_amount:
            print(f"Not enough {ingredient}.")
            sleep(0.5)
            print(f"Add {required_amount - resources[ingredient]} of {ingredient} to get started.")
            sleep(0.5)
            needs_refill = True

    return not needs_refill


def update_resources(coffee_choice: str) -> None:
    """Deduct every ingredient after a successful payment."""
    order_ingredients = list(MENU[coffee_choice]["ingredients"].keys())

    for index in range(len(order_ingredients)):
        ingredient = order_ingredients[index]
        resources[ingredient] -= MENU[coffee_choice]["ingredients"][ingredient]


def complete_purchase(
    total_paid: float, coffee_cost: float, coffee_name: str
) -> float:
    """Serve the coffee if the payment covers its price and return the price."""

    if total_paid >= coffee_cost:
        if total_paid > coffee_cost:
            sleep(0.5)
            print(f"Take your change {abs(coffee_cost - total_paid):.2f}")
        sleep(0.2)
        print(f"Delivering {coffee_name}")
        sleep(0.5)
        print("Please wait a few seconds")
        sleep(0.5)
        print(".", end="")
        sleep(1.0)
        print("  .", end="")
        sleep(1.0)
        print("   .")
        sleep(0.8)
        print(f"Here is your {coffee_name}! Enjoy!")
        sleep(0.8)
        return coffee_cost
    else:
        return 0


def process_coins(coffee: str) -> bool:
    """Collect coins and record the sale if the payment is sufficient."""
    global machine_money
    total = 0.0
    coin_values = {"quarters": 0.25, "dimes": 0.10, "nickels": 0.05, "pennies": 0.01}
    cost = MENU[coffee]["cost"]
    coin_types_processed = 0
    print(f"Insert Coins")
    try:
        for coin_type in coin_values:

            print(f"\n{coffee.capitalize()} = ${cost}")
            print(f"(${cost - total:.2f}) money you need to buy\n")
            coin_count = int(input(f"How many {coin_type}? (${coin_values[coin_type]:.2f}): "))
            total += coin_values[coin_type] * coin_count
            print(
                f"You insert ${coin_count * coin_values[coin_type]:.2f}\nTotal= ${total:.2f}\n"
            )
            purchase_amount = complete_purchase(
                total_paid=total, coffee_cost=cost, coffee_name=coffee
            )
            if purchase_amount:
                machine_money += purchase_amount
                return True

            coin_types_processed += 1
            if total < cost and len(coin_values) == coin_types_processed:
                print(f"Sorry that's not enough money. Money refunded {total:.2f}.")

    except ValueError:
        print("Please enter a whole number for each coin type.")
        return process_coins(coffee)

    return False


def refill_resources() -> None:
    """Add 500 units to each resource."""
    fill_amount = 500
    for resource in resources:
        unit = "ml"        
        resources[resource] += fill_amount       
        if resource == "coffee":
            unit = "g"
        print(f"Refilled the machine with {fill_amount} {unit} of {resource}")
        sleep(1.3)
        print(f"{resource}: {resources[resource]} {unit}.")
        sleep(0.7)

# print(f"{unit}.")            


def prepare_coffee() -> None:
    """Handle a coffee selection, payment, and resource deduction."""
    coffee_flavors = list(MENU.keys())

    show_coffee_menu()
    coffee = input(":\n").lower().strip()
    coffee_choice = get_valid_coffee(coffee, coffee_flavors)

    if not has_enough_resources(coffee_choice):
        print("The machine needs a refill.")
        return

    payment_successful = process_coins(coffee_choice)

    if payment_successful:
        update_resources(coffee_choice)


def settings_menu() -> None:
    """Display and handle the machine settings."""
    global machine_is_off
    print(f"\n1- custom recipe")
    print(f"2- Exit")
    print(f"3- Restart machine")
    print(f"4- Developer settings: resources, refill\n")
    print(f"Press any button to come back")
    option = input("")
    match option:
        case "0":
            report(current_money=machine_money)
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
            refill_resources()
        case _:
            print("Going back")

def main() -> None:
    """Run the coffee machine menu until the user exits."""

    print(art.coffee_ASCII)
    while not machine_is_off:

        print(f"\n1- Menu")
        print(f"2- Settings")
        print("Choose one by pressing or writing depending on your device:")
        option = input()
        match option:
            case "0":
                report(current_money=machine_money)
            case "1":
                prepare_coffee()
            case "2":
                settings_menu()
            case "41":
                refill_resources()
            case _:
                print("You must press or write 1 or 2")

    print("Finishing")
