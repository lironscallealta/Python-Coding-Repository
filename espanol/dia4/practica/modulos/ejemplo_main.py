"""
Ejemplo de llamada directa a una función y uso de la condición __name__ == "__main__".

Llamar a iniciar_juego() directamente funciona al ejecutar este archivo. Sin embargo, también
inicia el juego automáticamente si otro archivo importa este módulo.

La condición permite iniciar el juego al ejecutar este archivo y también permite
que otro archivo importe iniciar_juego() sin iniciar el juego automáticamente.
"""


def iniciar_juego():
    print("Iniciando el juego")


# Opción 1: llamar directamente a la función.
# Esto se ejecuta al correr el archivo y también al importarlo.
#
# iniciar_juego()


# Opción 2: usar la condición principal.
# Al ejecutar este archivo directamente, Python asigna "__main__" a __name__.
# Al importarlo desde otro archivo, __name__ recibe el nombre de este módulo.
# Así, iniciar_juego() solo se ejecuta automáticamente al correr este archivo directamente.
if __name__ == "__main__":
    iniciar_juego()
