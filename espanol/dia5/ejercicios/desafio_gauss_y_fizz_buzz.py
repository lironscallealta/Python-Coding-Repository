# DÍA 5: practicar range(), acumuladores y condicionales.

# 1. DESAFÍO DE GAUSS: sumar los números del 1 al 100.
# range(1, 101) incluye el 1 y termina antes del 101.
'''
Calcula la suma de los números del 1 al 100, incluyendo ambos extremos.
'''
total = 0
for i in range(1, 101):
    total += i
print(total)

# 2. FIZZBUZZ: recorrer los números y decidir qué mostrar.
# El operador % devuelve el resto: cero significa que la división es exacta.
'''
FizzBuzz
Escribe un programa que muestre automáticamente la solución de FizzBuzz. Estas son las reglas:
El programa debe mostrar cada número del 1 al 100, incluido el 100.
Si el número es divisible por 3, muestra "Fizz" en vez del número.
Si el número es divisible por 5, muestra "Buzz" en vez del número.
Si es divisible por 3 y por 5, como 15, muestra "FizzBuzz".
'''
# Revisar primero si es divisible por 3 y por 5.
# Así, 15 muestra FizzBuzz y no entra primero en la condición de Fizz.
for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")

    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
