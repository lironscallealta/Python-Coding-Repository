"""
Calculator Program
Goal: Build a calculator for addition, subtraction, multiplication, and division.
Demo: https://appbrewery.github.io/python-day10-demo/
"""

from art import logo as calculator_ascii

print(calculator_ascii)


def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


# Example: storing a function in a variable
my_favourite_calculation = add


# Function aliases for language practice
additionner = add
soustraire = subtract
multiplier = multiply
diviser = divide

addieren = add
subtrahieren = subtract
multiplizieren = multiply
dividieren = divide

sumar = add
restar = subtract
multiplicar = multiply
dividir = divide


operation = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}



playing = True
while playing:
    number1 = input("What's the first number?: ")

    while not number1.isdigit():
        number1 = input("Please enter a whole number: ")

    number1 = float(number1)

    while True:
        operation_number = 0
        print("Choose an operation: ")        
        for symbol in operation:
            operation_number += 1
            print(f"{operation_number}- {symbol}")
        operation_symbol = input()

        while operation_symbol not in operation:
            operation_symbol = input(
                f"Choose one of these operations: {list(operation.keys())}: "
            )

        number2 = input("What's the next number?: ")

        while not number2.isdigit():
            number2 = input("Please enter a whole number: ")

        number2 = float(number2)

        result = operation[operation_symbol](number1, number2)
        print(f"{number1} {operation_symbol} {number2} = {result}")

        continue_or_not = input(
            "Type 'y' to continue with the result, "
            "'n' to start a new calculation, or 'q' to quit: "
        ).strip().upper()

        while continue_or_not not in ["Y", "N", "Q"]:
            continue_or_not = input("Please type 'y', 'n', or 'q': ").strip().upper()

        if continue_or_not == "Y":
            number1 = result
        elif continue_or_not == "N":
            break
        else:
            playing = False
            break

print("Goodbye!")