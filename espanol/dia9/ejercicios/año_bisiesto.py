"""
Reglas para los años bisiestos:

- Un año divisible por 4 es bisiesto.
- Excepción: un año divisible por 100 no es bisiesto.
- Excepción a esa excepción: un año divisible por 400 sí es bisiesto.

Ejemplos:
- 2024 es divisible por 4, pero no por 100: es bisiesto.
- 1900 es divisible por 100, pero no por 400: no es bisiesto.
- 2000 es divisible por 400: es bisiesto.
"""

def is_leap_year(year):
   
    if year % 100 == 0:
        if year % 400 == 0:
            return True
        return False
    
    elif year % 4 == 0:
        return True #leap  
    
    else:
        return False

assert is_leap_year(2000) is True
assert is_leap_year(2020) is True
assert is_leap_year(2024) is True
assert is_leap_year(2400) is True
assert is_leap_year(1700) is False
assert is_leap_year(1989) is False
assert is_leap_year(2100) is False

print("¡Las 7 pruebas pasaron!")