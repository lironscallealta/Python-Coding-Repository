"""
Calculadora del amor

1. Cuenta cuántas veces aparecen las letras de TRUE en ambos nombres.
2. Cuenta cuántas veces aparecen las letras de LOVE en ambos nombres.
3. Combina ambos conteos para obtener el puntaje final.
"""

def format_name(name: str) -> str:
    return name.upper().strip().replace(" ", "")


first_name_man = "Angela Yu"
second_name_woman = "Jack Bauer"


def calculate_love_score(name1: str, name2: str) -> int:
    both_names = format_name(name1) + format_name(name2)
    first_word = "TRUE"
    second_word = "LOVE"

    true_count = 0
    love_count = 0

    for letter in both_names:
        if letter in first_word:
            true_count += 1

        if letter in second_word:
            love_count += 1

    if true_count >= 3 and love_count >= 3:
        print("¡Tienen buena química!")
    elif true_count >= 3:
        print("¡Mucho TRUE y poco LOVE!")
    elif love_count >= 3:
        print("¡Mucho LOVE y poco TRUE!")
    else:
        print("Solo hay una pequeña chispa.")

    return int(str(true_count) + str(love_count))
    


checking_love = calculate_love_score(first_name_man, second_name_woman)
print(f"Tu puntaje es: {checking_love}")