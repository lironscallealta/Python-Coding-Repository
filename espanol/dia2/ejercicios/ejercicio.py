altura = 1.70
peso = 84

# Calculadora del índice de masa corporal (IMC).
# Este ejercicio practica una fórmula: peso en kilogramos dividido
# por la altura en metros elevada al cuadrado.
imc = peso / altura**2

# int() elimina la parte decimal; no redondea al entero más cercano.
print(int(imc))
# round() redondea el resultado a una cifra decimal.
print(round(imc, 1))
