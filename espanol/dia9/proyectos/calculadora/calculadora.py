"""
Programa de calculadora
Objetivo: crear una calculadora para sumar, restar, multiplicar y dividir.
Demo: https://appbrewery.github.io/python-day10-demo/
"""

from arte import logo as calculator_ascii

print(calculator_ascii)


def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


# Ejemplo: guardar una función en una variable
my_favourite_calculation = add


# Alias de funciones para practicar idiomas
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
    number1 = input("¿Cuál es el primer número?: ")

    while not number1.isdigit():
        number1 = input("Escribe un número entero: ")

    number1 = float(number1)

    while True:
        operation_number = 0
        print("Elige una operación: ")        
        for symbol in operation:
            operation_number += 1
            print(f"{operation_number}- {symbol}")
        operation_symbol = input()

        while operation_symbol not in operation:
            operation_symbol = input(
                f"Elige una de estas operaciones: {list(operation.keys())}: "
            )

        number2 = input("¿Cuál es el siguiente número?: ")

        while not number2.isdigit():
            number2 = input("Escribe un número entero: ")

        number2 = float(number2)

        result = operation[operation_symbol](number1, number2)
        print(f"{number1} {operation_symbol} {number2} = {result}")

        continue_or_not = input(
            "Escribe 'y' para continuar con el resultado, "
            "'n' para iniciar otro cálculo o 'q' para salir: "
        ).strip().upper()

        while continue_or_not not in ["Y", "N", "Q"]:
            continue_or_not = input("Escribe 'y', 'n' o 'q': ").strip().upper()

        if continue_or_not == "Y":
            number1 = result
        elif continue_or_not == "N":
            break
        else:
            playing = False
            break

print("¡Adiós!")