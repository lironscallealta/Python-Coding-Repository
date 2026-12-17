"""
Calculator Program

Goal:
Build a calculator that can perform addition, subtraction,
multiplication, and division.

Demo:
https://appbrewery.github.io/python-day10-demo/

Storing Functions as Values:
A function can be stored in a variable and called through that variable.

Example:
def add(n1, n2):
    return n1 + n2

my_favourite_calculation = add
my_favourite_calculation(3, 5)  # Returns 8

PAUSE 1:
Write the subtract(), multiply(), and divide() functions.

PAUSE 2:
Create a dictionary that uses the mathematical operators as keys
and the corresponding functions as values:
"+", "-", "*", "/".

PAUSE 3:
Use the dictionary to perform a calculation.
For example, use it to multiply 4 by 8.

Program Functionality:
- Ask the user for the first number.
- Ask the user to choose an operator: +, -, *, or /.
- Ask the user for the second number.
- Calculate and display the result using the chosen operator.
- Ask whether the user wants to continue with the previous result.
- If yes, use the previous result as the first number and continue.
- If no, start a new calculation and clear the previous result.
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

operations = ["+", "-", "*", "/"]
operation = {"+": add, "-": subtract, "*": multiply, "/": divide}



choose_operation = input("write operation: ")
while choose_operation not in operations:
    choose_operation = input(f"write among this operations: {operations}:\n")


#print(operation[choose_operation])

