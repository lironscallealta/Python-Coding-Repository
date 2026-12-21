import arte as art
from mensajes import choose_number, msjs
from random import randint
from time import sleep
from funcionalidad import give_a_clue, wellcoming, how_many_lives, must_be_a_number, do_you_guess_or_not

def guess_the_game():

    win = False
    number_to_guess = randint(1, 100)
    wellcoming()
    lives = how_many_lives()
    print(f"Te quedan {lives} intentos para adivinar el número.")

    while not win or lives == 0:
        check_number = input(f"{msjs[choose_number]}: ")
        guess_number = must_be_a_number(check_number)
        win = do_you_guess_or_not(your_number_selection= guess_number,number_to_guess_= number_to_guess)
        give_a_clue(guess_number, number_to_guess)        
        if not win:
            lives -= 1
            print(f"Intentos restantes: {lives}")
      
    print("¡Ganaste!")
    sleep(3)
    print(art.winner)

guess_the_game()
