"""Calculadora de propinas.
Una cuenta de $150.00, repartida entre 5 personas, con un 12 % de propina,
da un total de $33.60 por persona, mostrado con dos decimales.
"""

monto_cuenta = int(input("¿Cuánto es el total de la cuenta?\n"))
while monto_cuenta < 10 or monto_cuenta > 500:
    monto_cuenta = int(
        input("La cuenta debe estar entre 10 y 500.\nInténtalo de nuevo:\n")
    )

porcentaje_propina = int(input("¿Qué porcentaje de propina quieres dejar: 10, 12 o 15?\n"))
while porcentaje_propina not in [10, 12, 15]:
    porcentaje_propina = int(
        input("¿Qué porcentaje de propina quieres dejar: 10, 12 o 15?\n")
    )

personas = int(input("¿Entre cuántas personas se divide la cuenta?\n"))
while personas < 1 or personas > 15:
    personas = int(input("La cantidad de personas debe estar entre 1 y 15.\n"))

# Agregar la propina al total y dividirlo entre las personas.
resultado = monto_cuenta * (1 + porcentaje_propina / 100) / personas
print(f"Cada persona debe pagar: ${resultado:.2f}")
