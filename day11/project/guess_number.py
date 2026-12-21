import art
from messages import choose_number, dificulty, levels, msjs, rules, wellcome
from random import randint
from time import sleep
from functionality import give_a_clue, wellcoming, how_many_lives, must_be_a_number, do_you_guess_or_not

def guess_the_game():

    win = False
    number_to_guess = randint(1, 100)
    wellcoming()
    lives = how_many_lives()
    print(f"You have {lives} attempts remaining to guess the number.")

    while not win or lives == 0:
        check_number = input(f"{msjs[choose_number]}: ")
        guess_number = must_be_a_number(check_number)
        win = do_you_guess_or_not(your_number_selection= guess_number,number_to_guess_= number_to_guess)
        give_a_clue(guess_number, number_to_guess)        
        if not win:
            lives -= 1
            print(f"Your lives: {lives}")
      
    print("You win!")
    sleep(3)
    print(art.winner)

guess_the_game()
