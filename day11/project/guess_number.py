import art
from messages import choose_number, dificulty, levels, msjs, rules, wellcome
from random import randint
from time import sleep
from functionality import wellcoming, how_many_lives, must_be_a_number, do_you_guess_or_not

number_to_guess = randint(1, 100)
msj_to_starts = wellcoming

def guess_the_game():
   
    lives = -1
    win = False
    guess_number = -1        
    
    msj_to_starts()
    lives = how_many_lives()
    print(f"You have {lives} attempts remaining to guess the number.")

    while not win or lives == 0:
        check_number = input(f"{msjs[choose_number]}: ")
        guess_number = must_be_a_number(check_number)
        win = do_you_guess_or_not(your_number_selection= guess_number,number_to_guess_= number_to_guess)
     
        if guess_number > number_to_guess:
            print("Too hight")
        else:
            print("Too low")
        if not win:
            lives -= 1
            print(f"Your lives: {lives}")
    
    print("You win!")
    sleep(3)
    print(art.winner)

guess_the_game()
