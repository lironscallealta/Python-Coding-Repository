# Primeros pasos: mostrar un saludo con print().
print("Hola, mundo")

# El salto de línea \n permite mostrar cada saludo en una línea distinta.
print("Hola, mundo\nHola, mundo")

# Concatenar cadenas y agregar un espacio entre ellas.
print("Hola" + " " + "amigo mío")

# input() recibe texto y strip() elimina espacios de los extremos.
nombre = input("¿Cómo te llamas?:\n").strip()
if nombre.isdigit() == False:
    print("Tu nombre es " + nombre.capitalize())
else:
    print("El nombre no puede ser un número")

# Usar la respuesta del apellido directamente, sin guardarla en otra variable.
print(
    "Hola, Sr. " + nombre + " " + input("¿Y tu apellido?:\n").capitalize().strip() + "!"
)

# len() cuenta los caracteres del texto ingresado.
apodo = input("¿Cuál es tu apodo?: ".strip())
longitud = len(apodo)
print(f"Tu apodo tiene esta cantidad de caracteres: {longitud}")

# Recomendaciones para los nombres de variables.
"""
No usar espacios entre palabras.
No comenzar con números.
No usar palabras reservadas y evitar nombres como print o input.
Elegir nombres claros que sean fáciles de escribir.
Seguir las convenciones de estilo del equipo cuando se trabaje en una empresa.
"""
