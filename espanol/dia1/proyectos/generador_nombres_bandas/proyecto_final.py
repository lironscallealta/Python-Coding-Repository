"""
Generador de nombres de bandas.

Pedir la ciudad donde creció el usuario y guardarla en una variable.
Pedir el nombre de una mascota y guardarlo en otra variable.
Combinar ambos nombres y mostrar el nombre de la banda.

Pista del ejercicio: usar un salto de línea si se quiere que el cursor
de entrada aparezca en una línea nueva.
"""

# Preparar las respuestas antes de construir el nombre.
ciudad = input("¿En qué ciudad creciste?: ").capitalize().strip()
mascota = input("¿Cómo se llama tu mascota?: ").capitalize().strip()

# Separar las dos respuestas con un espacio.
nombre_banda = ciudad + " " + mascota
print("Tu banda podría llamarse: " + nombre_banda)
