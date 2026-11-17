"""
Example of calling a function directly or using the __name__ == "__main__" guard.

Calling start_game() directly works when you run this file. However, it also
starts the game automatically if another file imports this module.

The guard lets this file start the game when run directly, while allowing
another file to import start_game() without starting the game automatically.
"""


def start_game():
    print("Starting the game")


# Option 1: Call the function directly.
# This runs when the file is executed, and also when it is imported.
#
# start_game()


# Option 2: Use the main guard.
# When you run this file directly, Python sets __name__ to "__main__".
# When another file imports it, __name__ is set to this module's name instead.
# Therefore, start_game() runs automatically only when this file is run directly.
if __name__ == "__main__":
    start_game()
