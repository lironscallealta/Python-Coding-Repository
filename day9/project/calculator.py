"""
Calculator Program
Goal: Build a calculator for addition, subtraction, multiplication, and division.
Demo: https://appbrewery.github.io/python-day10-demo/

Functions as values:
A function can be stored in a variable and called through that variable.
Example: my_favourite_calculation = add

PAUSE 1:
Write the subtract(), multiply(), and divide() functions.

PAUSE 2:
Create a dictionary that maps "+", "-", "*", and "/" to their functions.

PAUSE 3:
Use the dictionary to calculate 4 * 8.

Functionality:
- Ask for two numbers and a mathematical operator, then display the result.
- Ask whether to continue using the previous result or start a new calculation.
- Display the logo from art.py.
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


# Example
my_favourite_calculation = add

# Lenguages
# French
additionner = add
soustraire = subtract
multiplier = multiply
diviser = divide

# German
addieren = add
subtrahieren = subtract
multiplizieren = multiply
dividieren = divide

# spanish
summar = add
restar = subtract
multiplicar = multiply
dividir = divide
playing = True
again = False

while playing:

    operation = {"+": add, "-": subtract, "*": multiply, "/": divide}
    number1 = input("What's the first number?: ")
    number2 = input("Choose second number: ")
    while not number1.isdigit():
        number1 = input("Choose first number: ")

    while not number2.isdigit():
        number2 = input("What's the next number?: ")

    number1 = float(number1)
    number2 = float(number2)

    while True:

        choose_operation = input("write operation: ")
        while choose_operation not in operation:
            choose_operation = input(
                f"write among this operations: {operation.keys()}:\n"
            )

        result = operation[choose_operation](number1, number2)
        if again:
            new_result = operation[choose_operation](result, number2)
            print(f"{result} {choose_operation} {number2} = {new_result}")
        else:
            print(f"{number1} {choose_operation} {number2} = {result}")

        continue_or_not = input(
            f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: "
        ).upper()
        if continue_or_not != "Y":
            playing = False
            break

        number2 = input("What's the next number?: ")
        while not number2.isdigit():
            number2 = input("What's the next number?: ")
        number2 = float(number2)
        again = True


print("Good bye")
