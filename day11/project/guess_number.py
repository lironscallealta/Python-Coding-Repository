import art
from messages import choose_number, dificulty, levels, msjs, rules, wellcome
from random import randint
from time import sleep
from functionality import how_many_lives, must_be_a_number, do_you_guess_or_not

number_to_guess = randint(1, 100)

def guess_the_game():

    # Some variables
    lives = -1
    win = False
    guess_number = -1
    

    # messages
    # logo game
    print(f"{art.game_name}")
    # msj wellcome
    print(f"{msjs[wellcome]}")
    # msj with rules
    print(f"{msjs[rules]}")

    while not win or lives == 0:
        print(f"{msjs[choose_number]}")
        lives = how_many_lives()
        print(f"You have {lives} attempts remaining to guess the number.")

        while True:
            check_number = input(f"{msjs[choose_number]}: ")
            guess_number = must_be_a_number(check_number)
            do_you_guess_or_not(your_number_selection= guess_number,number_to_guess_= number_to_guess)
            if guess_number == number_to_guess:
                win = True
                break
            elif guess_number > number_to_guess:
                print("Too hight")
            else:
                print("Too low")

            lives -= 1
            print(f"Your lives: {lives}")

    # Finishing
    print("You win!")
    sleep(3)
    print(art.winner)

guess_the_game()
