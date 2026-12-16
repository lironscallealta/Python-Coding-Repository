"""
Calculadora del amor

¡Este es un desafío difícil!

Escribe calculate_love_score() para calcular la compatibilidad
entre dos nombres.

Instrucciones:
1. Cuenta cuántas veces aparecen las letras de TRUE en ambos nombres.
2. Cuenta cuántas veces aparecen las letras de LOVE en ambos nombres.
3. Combina ambos conteos para formar un puntaje de dos cifras e imprímelo.

Ejemplo:
name1 = "Angela Yu"
name2 = "Jack Bauer"

Las letras de TRUE aparecen 5 veces en total.
Las letras de LOVE aparecen 3 veces en total.
Puntaje del amor = 53

Ejemplo de llamada:
calculate_love_score("Kanye West", "Kim Kardashian")

Resultado esperado:
42

Los ejercicios de Udemy no tienen consola, así que no uses input().
Prueba la función con nombres escritos directamente en el código.
"""

def calculate_love_score(name1: str, name2: str) -> None:
    word_true = "TRUE"
    word_love = "LOVE"
    score_true = 0
    score_love = 0

    for letter in word_true: #TRUE
        for letter_name in name1.upper().strip(): #ANGELA
            if letter_name == letter:
                score_true +=1

    for letter in word_true: #TRUE
        for letter_name in name2.upper().strip(): #JACK
            if letter_name == letter:
                score_true +=1

    for letter in word_love: #LOVE
        for letter_name in name1.upper().strip(): #ANGELA
            if letter_name == letter:
                score_love +=1


    for letter in word_love: #LOVE
        for letter_name in  name2.upper().strip(): #JACK
            if letter_name == letter:
                score_love +=1




    result = f"{score_true}{score_love}"
    result = int(result)
    print(result)

    


# Prueba la función con nombres escritos directamente.
calculate_love_score("Angela Yu", "Jack Bauer")