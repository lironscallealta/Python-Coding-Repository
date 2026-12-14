# DÍA 5: GENERADOR DE CONTRASEÑAS
# Lee las secciones numeradas para seguir ambas versiones paso a paso.
# Se conservan las instrucciones y la lógica del desafío original.

'''
Versión sencilla
Genera la contraseña en orden: letras, símbolos y números. Si la persona quiere
4 letras, 2 símbolos y 3 números, la contraseña podría verse así:
fgdx$*924
Las letras quedan juntas.
Los símbolos también quedan juntos, seguidos por los números. Intenta resolver primero esta versión.
'''

'''
Versión avanzada
Cuando completes la versión sencilla, puedes intentar la versión avanzada. 
En esta versión, la contraseña final no sigue un patrón. El ejemplo anterior podría verse así:
x$d24g*f9
Cada vez que generes una contraseña, cambiará la posición de los símbolos, números y letras. 
Esto dificulta que alguien pueda adivinar la contraseña.
Una habilidad importante al programar es investigar cómo resolver lo que necesitas. 
Usa tu razonamiento y consulta la documentación para encontrar funciones. Si te atascas, busca una pista para esta versión avanzada.
'''
# 1. HERRAMIENTAS Y CARACTERES DISPONIBLES
# random.choice() elige un elemento; random.shuffle() mezcla una lista.
import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

# 2. PRUEBA DEL OPERADOR MÓDULO (%)
# Esta primera entrada es una prueba independiente y no define la longitud de la contraseña.
# Como numbers tiene 10 elementos, se muestra el resto de dividir por 10.
number_input = int(input("número: "))
print(number_input % len(numbers))

# 3. SOLICITAR CANTIDAD DE CARACTERES
# input() returns text and int() converts it to an integer.
# Both versions below use the same counts.
print("¡Bienvenido al generador de contraseñas!")
nr_letters = int(input("¿Cuántas letras quieres en tu contraseña?\n"))
nr_symbols = int(input(f"¿Cuántos símbolos quieres?\n"))
nr_numbers = int(input(f"¿Cuántos números quieres?\n"))

# 4. VERSIÓN SENCILLA: CREAR LA CONTRASEÑA EN ORDEN
# Estos ciclos toman los primeros caracteres de cada lista sin elegirlos al azar.
# Por ejemplo, 4 letras + 2 símbolos + 3 números produce abcd!#012.
# Cada cantidad debe caber en su lista para evitar un IndexError.
password = ""

for letter in range(nr_letters):
    password += letters[letter]

for symbol in range(nr_symbols):
    password += symbols[symbol]

for number in range(nr_numbers):
    password += numbers[number]
print(f"longitud de la contraseña: {len(password)} password: {password}")

# 5. MEZCLAR LOS CARACTERES DE LA VERSIÓN SENCILLA
# list(password) convierte la cadena en una lista de caracteres.
# Elegir caracteres hasta incluirlos todos sin repetirlos en new_password.
# Este método requiere que los caracteres originales sean distintos.
# Si todas las cantidades son cero, random.choice() recibe una lista vacía.

password = list(password)
new_password = []

while True:
    randomness = random.choice(password)
    if randomness not in new_password:
        new_password += randomness
    if len(new_password) == len(password):
        break
print(f"longitud de la contraseña: {len(new_password)} nueva contraseña: {new_password}")

# 6. CONVERTIR LA LISTA A UNA CADENA
# Concatenar cada carácter para mostrar la contraseña sin corchetes.
new_password_string = ""
for letter in new_password:
    new_password_string += letter
print(f"This is the nueva contraseña: {new_password_string}")

# 7. VERSIÓN AVANZADA: ELEGIR NUEVOS CARACTERES AL AZAR
# Estos ciclos revisan password (la lista de la versión sencilla),
# en vez de hard_password, por eso la nueva contraseña puede repetir caracteres.
# Si la versión sencilla usó una categoría completa (52 letras, 9 símbolos o 10 dígitos),
# el ciclo while de esa categoría no encontrará un carácter distinto y no terminará.
hard_password = ""

for letter in range(nr_letters):
    while True:
        letter_random = random.choice(letters)
        if letter_random not in password:
            hard_password += letter_random
            break

for symbol in range(nr_symbols):
    while True:
        symbol_random = random.choice(symbols)
        if symbol_random not in password:
            hard_password += symbol_random
            break

for number in range(nr_numbers):
    while True:
        number_random = random.choice(numbers)
        if number_random not in password:
            hard_password += number_random
            break

print(f"longitud contraseña avanzada: {len(hard_password)} hard password: {hard_password}")
# 8. MEZCLAR LA VERSIÓN AVANZADA
# shuffle() cambia el orden de la lista.
# El resultado final es una lista; aquí no se vuelve a unir en una cadena.
hard_password = list(hard_password)
print(hard_password)
random.shuffle(hard_password)
print(f"nuevo orden: {hard_password}")

