#     __  ___       __
#    / / / (_)___ _/ /_  ___  _____
#   / /_/ / / __ '/ __ \/ _ \/ ___/
#  / __  / / /_/ / / / /  __/ /
# /_/ ///_/\__, /_/ /_/\___/_/
#    / /  /____/_      _____  _____
#   / /   / __ \ | /| / / _ \/ ___/
#  / /___/ /_/ / |/ |/ /  __/ /
# /_____/\____/|__/|__/\___/_/
# You're right! Current score: 1.
# Compare A: 9GAG, a Social media platform, from China.

#  _    __
# | |  / /____
# | | / / ___/
# | |/ (__  )
# |___/____(_)
# Against B: Kylie Jenner, a Reality TV personality and businesswoman and Self-Made Billionaire, from United States.
# Who has more followers? Type 'A' or 'B':

from game_data import data
from random import choice
import art


def keep_going(a: int, b: int) -> bool:

    your_choose = input("Who has more followers? Type 'A' or 'B':").upper().strip()
    while your_choose not in ["A", "B"]:
        your_choose = input("Who has more followers? Type 'A' or 'B':").upper().strip()

    if your_choose == "A":
        if a > b:
            return True
        else:
            return False
    else:  
        if b > a:
            return True
        else:
            return False

print(art.logo)

option_a = choice(data)
print(f"Compare A: {option_a["name"]}, a {option_a["description"]}, from {option_a["country"]}.")

print(art.vs)

option_b = choice(data)
print(f"Compare B: {option_b["name"]}, a {option_b["description"]}, from {option_b["country"]}.")
go_playin = keep_going(option_a["follower_count"], option_b["follower_count"])


while go_playin:


    option_a = option_b
    print(f"Compare A: {option_a["name"]}, a {option_a["description"]}, from {option_a["country"]}.")
    followers_a = option_a["follower_count"]
    print(art.vs)

    option_b = choice(data)
    print(f"Compare B: {option_b["name"]}, a {option_b["description"]}, from {option_b["country"]}.")
    follwers_b = option_b["follower_count"]
   
    go_playin = keep_going(option_a["follower_count"], option_b["follower_count"])


print("Game over")
   
