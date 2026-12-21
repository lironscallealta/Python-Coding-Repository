import art
import messages as ms

level = ["easy", "hard"]
again = True

# messages
# logo game
print(f"{art.game_name}")
# msj wellcome
print(f"{ms.msj[ms.wellcome]}")
# msj with rules
print(f"{ms.msj[ms.rules]}")


# level options
level_selection = input(f"{ms.msj[ms.dificulty]}:\n")
while level_selection not in level:
    level_selection = input(f"{ms.msj[ms.dificulty]}:\n").lower().strip()

