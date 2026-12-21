def user_format() -> dict:

    name_user = input("¿Cuál es tu nombre?: ").capitalize()
    while not name_user.isalpha() or name_user.isspace():
        print(f"Algo salió mal. Escribe correctamente tu nombre.")
        name_user = input("¿Cuál es tu nombre?: ").capitalize()

    surname_user = input("¿Cuál es tu apellido?: ").capitalize()
    while not surname_user.isalpha() or surname_user.isspace():
        print(f"Algo salió mal. Escribe correctamente tu nombre.")
        surname_user = input("¿Cuál es tu apellido?: ").capitalize()

    full_name_str = name_user + " " + surname_user
    user_last_word = name_user[-1]

    if user_last_word in ["a"]:
        mr_or_ms = "Sra."

    else:
        mr_or_ms = "Sr."

    user_information = {
        "name": name_user,
        "surname": surname_user,
        "last word": user_last_word,
        "full name": full_name_str,
        "mr or ms": mr_or_ms,
    }
    return user_information


def bid() -> int: 
    your_bid = input("¿Cuál es tu oferta?: $")
    while not your_bid.isdigit():  # False (cambia True), #False
        your_bid = input("Escribe un monto válido.\n¿Cuál es tu oferta?: $")

    print(f"Tu oferta es de ${your_bid}")
    return int(your_bid)


def highest_bid(bids: dict[str, int]) -> tuple[str,  int] :
    
    highest_amount = 0
    highest_name = ""

    for name in bids:
            amount = bids[name]
            if amount > highest_amount:
                highest_amount = amount
                highest_name = name
    return (highest_name, highest_amount)
