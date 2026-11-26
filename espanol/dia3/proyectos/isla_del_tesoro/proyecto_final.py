ARTE = r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
'''

def pregunta_para_avanzar(numero_pregunta: int) -> bool:

    match numero_pregunta:
        case 1:
            print(f"Estás en una encrucijada. ¿Hacia dónde quieres ir?")
            izquierda_o_derecha = input("Escribe 'izquierda' o 'derecha':\n").lower().rstrip()
            while izquierda_o_derecha not in ["izquierda", "derecha"]:
                izquierda_o_derecha = input("Debes escribir 'izquierda' o 'derecha':\n").lower().rstrip()
            if izquierda_o_derecha == "izquierda":

                return True
            else:
                print("Caíste en un agujero.")
                return False
        case 2:
            print(
                "Llegaste a un lago. Hay una isla en el centro."
            )
            nadar_o_esperar = (
                input("Escribe 'esperar' para esperar un bote o 'nadar' para cruzar nadando.\n")
                .lower()
                .rstrip()
            )
            while nadar_o_esperar not in ["nadar", "esperar"]:
                nadar_o_esperar = input("Debes escribir 'nadar' o 'esperar':\n").lower().rstrip()
            if nadar_o_esperar == "esperar":

                return True
            else:
                print("Te atacaron unas truchas.")
                return False

        case 3:
            print("Llegaste a la isla sin sufrir daños. Hay una casa con 3 puertas.")
            puerta_elegida = (
                input("Una roja, una amarilla y una azul. ¿Qué color eliges?\n")
                .lower()
                .rstrip()
            )

            if puerta_elegida == "amarilla":
                print("¡Ganaste!")
                return True
            elif puerta_elegida == "roja":
                print("Te quemaste con el fuego.")
                return False
            elif puerta_elegida == "azul":
                print("Te devoró una bestia.")
                return False
            else:
                return False

        case _:
            return False

def juego():
    pregunta_actual = 0
    print(ARTE)    
    
    print("Bienvenido a la Isla del Tesoro.")
    print("Tu misión es encontrar el tesoro.")
    pregunta_actual += 1
    avanzando = pregunta_para_avanzar(pregunta_actual)
    if avanzando == True:
        pregunta_actual += 1
        avanzando = pregunta_para_avanzar(pregunta_actual)
        if avanzando == True:
            pregunta_actual += 1
            avanzando = pregunta_para_avanzar(pregunta_actual)
            if avanzando == True:
                pregunta_actual += 1
    if not avanzando:
        print("Fin del juego")
    else:
        print("¡Eres el mejor!")

juego()