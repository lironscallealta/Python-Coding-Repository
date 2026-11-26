"""Puedes combinar distintas condiciones mediante operadores lógicos.

A and B # Ambas condiciones deben ser verdaderas
C or D # Al menos una condición debe ser verdadera
not E # Es verdadero cuando la condición E es falsa

Entrada gratuita entre los 45 y los 55 años
Actualiza el código para que las personas de 45 a 55 años (ambos incluidos)
puedan subir gratis. Usa operadores lógicos para comprobar que la edad
sea mayor o igual que 45 y menor o igual que 55.

NOTA: La advertencia de simplificación es solo una sugerencia.
Puedes aceptarla o ignorarla. Esta lección presenta los operadores
lógicos and, or y not. Conserva el ejemplo con and en el comentario
para poder repasarlo más adelante.
"""

print("¡Bienvenido a la montaña rusa!")
altura = int(input("¿Cuál es tu altura en cm? "))
cuenta = 0

'''
if altura >= 120:
    print("¡Puedes subir a la montaña rusa!")
    edad = int(input("¿Cuántos años tienes? "))
    if edad < 12:
        cuenta = 5
        print("Las entradas infantiles cuestan $5.")
    elif edad <= 18:
        cuenta = 7
        print("Las entradas juveniles cuestan $7.")
    else:
        cuenta = 12
        print("Las entradas para adultos cuestan $12.")

    quiere_foto = input("¿Quieres una foto? S o N. ")
    if quiere_foto == "S":
        cuenta += 3

    print(f"Tu cuenta final es ${cuenta}")

else:
    print("Lo siento, debes crecer un poco más para poder subir.")
'''
if altura >= 120:
    print("¡Puedes subir a la montaña rusa!")
    edad = int(input("¿Cuántos años tienes? "))
    if edad < 12:
        cuenta = 5
        print("Las entradas infantiles cuestan $5.")
    elif edad <= 18:
        cuenta = 7
        print("Las entradas juveniles cuestan $7.")
    elif 45 <= edad <=55:  #edad >= 45 and edad <=55:
        cuenta = 0
        print("Las entradas para personas de 45 a 55 años son gratis.")
    else:
        cuenta = 12
        print("Las entradas para adultos cuestan $12.")

    quiere_foto = input("¿Quieres una foto? S o N. ")
    if quiere_foto == "S":
        cuenta += 3

    print(f"Tu cuenta final es ${cuenta}")

else:
    print("Lo siento, debes crecer un poco más para poder subir.")
