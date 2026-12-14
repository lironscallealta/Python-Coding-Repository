"""
Los módulos de Python permiten organizar y reutilizar código entre archivos.
Usa `import modulo` para acceder a sus nombres mediante el módulo, o
`from module import name` to use a specific name directly.

random.random() devuelve un decimal en el rango 0.0 <= x < 1.0.
Multiplicar ese resultado por 10 da un decimal en el rango 0.0 <= x < 10.0.
random.uniform(1, 10) devuelve un decimal entre 1.0 y 10.0.
El límite superior podría aparecer por el redondeo de punto flotante.
random.randint(1, 100) devuelve un entero en el rango 1 <= x <= 100.
"""

import random

import mi_modulo as my_module
from mi_otro_modulo import lista_numeros as list_numbers, jugando as playing

random_number = random.random()
random_integer = random.randint(1, 100)
random_float = random.uniform(1, 10)

print(f"Decimal aleatorio desde 0.0 hasta menos de 10.0: {random_number * 10}")
print(f"Entero aleatorio entre 1 y 100, ambos incluidos: {random_integer}")
print(f"Valor de mi_numero importado desde mi_modulo: {my_module.mi_numero}")
print(f"Jugando: {playing}. Segundo número de lista_numeros: {list_numbers[1]}")
print(f"Decimal aleatorio entre 1.0 y 10.0: {random_float}")