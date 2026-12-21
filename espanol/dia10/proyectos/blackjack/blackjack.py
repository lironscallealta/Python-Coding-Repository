from random import choice
from arte import logo

def deal_card() -> int:
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return choice(cards)

def calculate_score(cards: list) -> int:
    '''recibe una lista de cartas y devuelve su puntaje'''
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(u_score, c_score):
    if u_score == c_score:
            return "Empate"
    elif c_score == 0:
        return "Pierdes: la banca tiene blackjack"
    elif u_score == 0:
        return "Ganas con blackjack"
    elif u_score > 21:
        return "Te pasaste de 21. Pierdes"
    elif c_score > 21:
        return "La banca se pasó de 21. Ganas"
    elif u_score > c_score:
        return "Ganas"
    else:
        return "Pierdes"

def black_jack(): 

    user_cards = []
    computer_cards = []
    is_game_over = False
    computer_score = -1
    user_score = -1
    print(logo)

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Tus cartas: {user_cards}, puntaje actual: {user_score}")
        print(f"Primera carta de la banca: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Escribe 'y' para pedir otra carta o 'n' para plantarte: ")
            if user_should_deal == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True 

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"Tus cartas finales: {user_cards}, puntaje final: {user_score}")
    print(f"Cartas finales de la banca: {user_cards}, puntaje final: {computer_score}")
    print(compare(user_score, computer_score))

playing = True
while playing:
    play_game = input("¿Quieres jugar? Escribe 'y' o 'n': ").strip().lower()
    if play_game == "y":
        print("\n" * 20)
        black_jack()
    else:
        playing = False
