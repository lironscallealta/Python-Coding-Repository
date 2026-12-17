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

while True:
    operations = ["+", "-", "*", "/"]
    operation = {"+": add, "-": subtract, "*": multiply, "/": divide}

    number1 = int(input("Choose first number: "))
    number2 = int(input("Choose second number: "))

    choose_operation = input("write operation: ")
    while choose_operation not in operations:
        choose_operation = input(f"write among this operations: {operations}:\n")

    result = operation[choose_operation](number1, number2)
    print(result)

    continue_or_not = input("Do you want to continue").upper()
    if continue_or_not != "YES":
        break

print("Good bye")
