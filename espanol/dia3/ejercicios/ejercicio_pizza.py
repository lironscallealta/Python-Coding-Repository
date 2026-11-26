"""¡Felicitaciones! Conseguiste un trabajo en Python Pizza. Tu primera tarea es crear un programa automático de pedidos de pizza.

Calcula la cuenta final según el pedido del usuario. Usa la función input() para obtener sus preferencias
y luego suma el total del pedido e indica cuánto debe pagar.

Pizza pequeña (P): $15

Pizza mediana (M): $20

Pizza grande (G): $25

Agregar pepperoni a una pizza pequeña (S o N): +$2

Agregar pepperoni a una pizza mediana o grande (S o N): +$3

Agregar queso extra a una pizza de cualquier tamaño (S o N): +$1

Ejemplo de interacción
¡Bienvenido al servicio de pedidos de Python Pizza!
¿Qué tamaño de pizza quieres? P, M o G: G
¿Quieres pepperoni en tu pizza? S o N: S
¿Quieres queso extra? S o N: N
Tu cuenta final es: $28."""

print("¡Bienvenido al servicio de pedidos de Python Pizza!")
tamano = input("¿Qué tamaño de pizza quieres? P, M o G: ").upper()
while tamano not in ["P", "M", "G"]:
    tamano = input("¿Qué tamaño de pizza quieres? P, M o G: ").upper()
pepperoni = input("¿Quieres pepperoni en tu pizza? S o N: ").upper()
queso_extra = input("¿Quieres queso extra? S o N: ").upper()

# TODO: Calcula cuánto se debe pagar según el tamaño elegido.
# TODO: Calcula cuánto agregar a la cuenta según la elección de pepperoni.
# TODO: Calcula el total final según si se quiere queso extra.

cuenta = 0

# Tamaño
if tamano == "P":
    cuenta = 15

elif tamano == "M":
    cuenta = 20

else:
    cuenta = 25

# Pepperoni
if pepperoni == "S":
    if tamano != "P":
        cuenta += 3
    else:
        cuenta += 2

# Queso
if queso_extra == "S":
    cuenta += 1

print(f"Tu cuenta final es: ${cuenta}")
