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


# ganador b pasa a ser a
option_a = choice(data)["name"]
print("a - ",option_a)
input()
option_b = choice(data)["name"]
print("b - ", option_b)
input()
# followers_a = option_a["follower_count"]
# followers_b = option_b["follower_count"]
while True:
    option_a = option_b
    print("a - ", option_a)
    input()
    option_b = choice(data)["name"]
    print("b -", option_b)
    input()


def keep_going(a: int, b: int) -> bool:
    if a > b:
        return True
    else:
        return False
