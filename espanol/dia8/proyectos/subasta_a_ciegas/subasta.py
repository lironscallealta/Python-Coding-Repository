import arte as art
from funcionalidad import bid, user_format, highest_bid

print(art.logo)

# TODO 1: Pedir los datos al usuario
# TODO 2: Guardar los datos en un diccionario {nombre: oferta}
# TODO 3: Preguntar si hay más ofertas
# TODO 4: Comparar las ofertas del diccionario


should_continue = True
bids = {}

while should_continue:

    user = user_format()
    name = user["name"]
    surname = user["surname"]
    full_name_str = user["full name"]
    sex = user["mr or ms"]
    bid_amount = bid()
    more_bidders = ""
    bids[full_name_str] = bid_amount

    print(f"Bienvenido/a {sex} {surname}")

    while more_bidders not in ["YES", "NO"]:
        more_bidders = input("¿Hay más participantes? Escribe 'yes' o 'no': ").strip().upper()
        if more_bidders == "NO":
            should_continue = False

    bidders = highest_bid(bids)
    highest_name = bidders[0]
    highest_amount = bidders[1]

    bids[highest_name] = highest_amount

    if not should_continue:
        print(f"La oferta ganadora es de {highest_name} por ${highest_amount}")
