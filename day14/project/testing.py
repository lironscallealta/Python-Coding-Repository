def process_coins() -> float:
    total = 0
    money_amounts = {"quarters": 0.25, "dimes": 0.10, "nickles": 0.05, "pennies": 0.01}
    try:
        amount_quarters = int(input("how many quarters?: "))
        total += money_amounts["quarters"] * amount_quarters
        amount_dimes = int(input("How many dimes?: "))
        total += money_amounts["dimes"] * amount_dimes
        amount_nickles = int(input("How many nickles?: "))
        total += money_amounts["nickles"] * amount_nickles
        amount_pennies = int(input("How many pennies?: "))
        total += money_amounts["pennies"] * amount_pennies
        print(total)
        return total
    except ValueError:
        print("Please enter a whole number for each coin type.")
        return process_coins()


process_coins()
