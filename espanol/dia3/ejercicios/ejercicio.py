peso = 85
altura = 1.85

imc = peso / (altura**2)

"""
Calculadora de IMC con interpretación
Agrega sentencias if/elif/else a la calculadora de IMC para interpretar los valores calculados.

Si el imc es menor que 18.5 (sin incluirlo), muestra "bajo peso"

Si el imc está entre 18.5 (incluido) y 25 (sin incluirlo), muestra "peso normal"

Si el imc es 25 o mayor, muestra "sobrepeso"
"""

# 🚨 No modifiques los valores anteriores
# Escribe tu código debajo 👇

if imc < 18.5:
    print("bajo peso")
elif imc >= 18.5 and imc < 25:
    print("peso normal")
else:
    print("sobrepeso")
