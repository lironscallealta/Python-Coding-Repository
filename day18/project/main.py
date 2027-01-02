from turtle import Turtle, Screen
from random import choice

"""
Turtle Coordinate System (default window: width = 500, height = 400)

                      +200 (y)
                         ^
                         |
                         |          * (x > 0, y > 0)
                         |
  -250 (x) <------------(0, 0)------------> +250 (x)
                         |
                         |
                         |
                         v
                      -200 (y)
"""

screen = Screen()
screen.setup(width=500, height=400)
screen.title("Who wins?")
colors_sets = ["red", "green", "yellow", "blue", "black", "purple"]


def changing_orden_colors(colors: list[str]) -> list[str]:
    new_orden_list = []

    for _ in range(len(colors)):
        new_orden = choice(colors)
        while new_orden in new_orden_list:
            new_orden = choice(colors)
        new_orden_list.append(new_orden)

    return new_orden_list


def position_and_amount_of_turtles() -> dict[str, int]:
    coor_x = -230
    coor_y = 0
    initial_separation = 0
    number_turtles = 0
    info_essencial = {
        "coor_x": coor_x,
        "coor_y": coor_y,
        "initial_separation": initial_separation,
        "numbers_turtles": number_turtles,
    }

    while True:
        check_amount_tortles = screen.textinput(
            "Write a number between 2 and 6",
            "How many competitors do you want to challenge?",
        )
        if check_amount_tortles is not None and check_amount_tortles.isdigit():
            number_turtles = int(check_amount_tortles)
            if 2 <= number_turtles <= 6:
                match number_turtles:
                    case 2:
                        coor_y = -100
                        initial_separation = 200
                        info_essencial["coor_y"] = coor_y

                        break
                    case 3:
                        coor_y = -150
                        initial_separation = 150
                        info_essencial["coor_y"] = coor_y

                        break
                    case 4:
                        coor_y = -100
                        initial_separation = 80
                        info_essencial["coor_y"] = coor_y

                        break
                    case _:
                        coor_y = -100
                        initial_separation = 50
                        info_essencial["coor_y"] = coor_y

                        break
    info_essencial["initial_separation"] = initial_separation
    info_essencial["numbers_turtles"] = number_turtles
    return info_essencial


def colors_and_shapes_and_objets(
    colors: list[str], how_many_turtles: int
) -> dict[str, Turtle]:
    turtles = {}
    for _ in range(how_many_turtles):
        turtles[f"turtle_{_}"] = Turtle()
        turtle = turtles[f"turtle_{_}"]
        turtle.shape("turtle")
        turtle.color(colors[_])
    return turtles


def checkin_list_len(len_turtle: dict[str, Turtle], len_colors: list[str]) -> None:
    while len(len_turtle) < len(len_colors):
        len_colors.pop(-1)


def turtles_in_places(positions: dict[str, int], turtles: dict[str, Turtle]) -> None:
    separation = 0
    for turtle_key in turtles:
        turtle = turtles[turtle_key]
        turtle.penup()
        turtle.goto(x=positions["coor_x"], y=positions["coor_y"] + separation)
        separation += positions["initial_separation"]
        turtle.pendown()


def betting(colors_list :list[str]) -> str:

    while True:
        user_bet = screen.textinput(
            title=f"Make your bet",
            prompt=f"Which turtle will win the race ?\nEnter a color:{colors_list}",
        )
        if user_bet in colors_list:
            return user_bet

def speeds(max_speend: int) -> int:
    from random import randint
    speed = randint(0,max_speend)
    return speed

def race(turtles: dict[str, Turtle]):
    while True:
        for _ in turtles:
            turtle_object = turtles[_]
            velocity = speeds(10)
            turtle_object.fd(velocity)        
    
    
def program():
    positions_and_numbers_of_turtles = position_and_amount_of_turtles()
    number_turtles = positions_and_numbers_of_turtles["numbers_turtles"]
    new_list_colors = changing_orden_colors(colors_sets)
    turtles = colors_and_shapes_and_objets(
        colors=new_list_colors, how_many_turtles=number_turtles
    )
    checkin_list_len(len_turtle=turtles, len_colors=new_list_colors)
    turtles_in_places(positions=positions_and_numbers_of_turtles, turtles=turtles)
    your_bet = betting(new_list_colors)
    race(turtles)

program()

screen.exitonclick()
