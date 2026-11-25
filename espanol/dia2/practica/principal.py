# len() permite conocer la longitud de una cadena y de otras colecciones.
# Si recibe un número, como len(12345), produce un TypeError.

# type() muestra el tipo de un valor: str, int, float o bool.
print("Tipos de datos")
numero_entero = 1
numero_decimal = 1.5
texto = "Cualquier texto que escribas"
valor_booleano = True
print("Tipos de las variables:")
print(
    f"{type(numero_entero)} : entero\n{type(numero_decimal)} : decimal\n"
    f"{type(texto)} : cadena\n{type(valor_booleano)} : booleano\n"
)
print("Ejemplo de concatenación")
print("45" + "45")
print(f"45 + 45")
print(f"{45 + 45}")
print(45 + 45)
print()

# Convertir valores a otros tipos de datos.
print("Conversión de tipos")
convertido_a_entero = int(numero_decimal)
convertido_a_decimal = float(numero_entero)
convertido_a_texto = str(numero_decimal)
booleano_a_texto = str(valor_booleano)
print(
    f"{type(convertido_a_entero)} : {convertido_a_entero}\n"
    f"{type(convertido_a_decimal)} : {convertido_a_decimal}"
)
print(
    f"{type(convertido_a_texto)} : {convertido_a_texto}\n"
    f"{type(booleano_a_texto)} : {booleano_a_texto}"
)
print("Mi edad es " + str(20))
print(type(1.1))
print(type("Hola"))
print(type(1))
print(type(False))

# input() devuelve texto; int() lo convierte a un número entero.
edad = int(input("¿Cuál es tu edad?\n"))
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")
