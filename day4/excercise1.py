"""Figure out how to pick a random name from the list of friends."""

import random
from time import sleep

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
who_pays_msj = "The one who's gonna pay is"


while True:
    randomness = random.randint(0, 4)
    who_pays_name = friends[randomness]
    print("We will playing who's gonna pay the bills today")
    print(f"{who_pays_msj}: {who_pays_name}")
    playing = input("Do you want to keep playing [Y,N]: ").rstrip().upper()
    while playing not in ["Y", "N"]:
        playing = input("Do you want to keep playing [Y,N]: ").rstrip().upper()
    if playing == "N":
        print("See you...")
        break
    sleep(1)
