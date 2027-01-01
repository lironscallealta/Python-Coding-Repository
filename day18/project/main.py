from turtle import Turtle, Screen
from random import choice, choices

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

tim = Turtle()
screen = Screen()
screen.setup(width=500, height=400)
colors = ["red", "blue", "green", "yellow"]
is_a_number = False
screen.title("Who wins?")
number_tortles = 0
turtles = {}
separation = 0
coor_x = -230
coor_y = 0
initial_separation = 0
colors_sets = ["red", "green", "yellow", "blue", "black", "purple"]


def changing_orden_colors(colors: list[str]) -> list[str]:

    new_orden_list = []

    for _ in range(len(colors)):
        new_orden = choice(colors_sets)
        while new_orden in new_orden_list:
            new_orden = choice(colors_sets)
        new_orden_list.append(new_orden)

    return new_orden_list


new_list_colors = changing_orden_colors(colors_sets)


is_a_number_correct = False
while not is_a_number_correct:
    check_amount_tortles = screen.textinput(
        "Write a number between 2 and 6",
        "How many competitors do you want to challenge?",
    )
    if check_amount_tortles is not None and check_amount_tortles.isdigit():
        number_tortles = int(check_amount_tortles)
        if 2 <= number_tortles <= 6:
            is_a_number_correct = True
            match number_tortles:
                case 2:
                    coor_y = -100
                    initial_separation = 200
                    break
                case 3:
                    coor_y = -150
                    initial_separation = 150
                    break
                case 4:
                    coor_y = -100
                    initial_separation = 80
                    break
                case _:
                    coor_y = -100
                    initial_separation = 50
                    break


for _ in range(number_tortles):
    turtles[f"turtle_{_}"] = Turtle()
    turtle = turtles[f"turtle_{_}"]
    turtle.shape("turtle")
    turtle.color(new_list_colors[_])

# alf = Turtle()
# alf.color()

while len(turtles) < len(new_list_colors):
    new_list_colors.pop(-1)




for turtle in turtles:

    turtle = turtles[turtle]
    turtle.penup()
    turtle.goto(x=coor_x, y=coor_y + separation)
    separation += initial_separation
    turtle.pendown()


bet = True
while bet:
    user_bet = screen.textinput(
        title=f"Make your bet",
        prompt=f"Which turtle will win the race ?\nEnter a color:{new_list_colors}",
    )
    if user_bet in colors_sets:
        bet = False


screen.exitonclick()
