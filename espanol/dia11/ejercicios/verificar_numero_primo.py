"""
Comprobador de números primos

Un número primo es un entero mayor que 1 que solo es divisible por 1
y por sí mismo.

Escribe una función llamada is_prime() que reciba un número y devuelva True
si es primo, o False en caso contrario.

Ejemplos:
- 7 es primo porque solo es divisible por 1 y por 7.
- 4 no es primo porque también es divisible por 2.
- 2 es primo.
- 1 no es primo.

Entradas de ejemplo y resultados esperados:
- is_prime(73) -> True
- is_prime(75) -> False
"""

def is_prime(num):
    if num != 1:
        if num % num == 0 and num % 1 == 0:
            for number in range(2, num):
                if num % number == 0:
                    return False
            return True    
    else:
        return False


assert is_prime(73) is True
assert is_prime(75) is False
assert is_prime(2) is True
assert is_prime(1) is False
assert is_prime(7) is True
assert is_prime(4) is False

print("¡Todas las pruebas de números primos pasaron!")


def is_prime_solution_2(num):
    if num == 2:
        return True
    if num == 1:
        return False
 
    # Recorre los números entre 2 y el valor recibido
    for i in range(2, num):
        # Comprueba si num es divisible por un posible divisor
        if num % i == 0:
            return False
 
    # Este return queda fuera del for: se ejecuta si termina el ciclo sin encontrar divisores. Por eso es primo.
    return True