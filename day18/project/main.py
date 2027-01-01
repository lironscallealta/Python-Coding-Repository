from turtle import Turtle, Screen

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
is_a_number_correct = False
number_tortles = 0
turtles = {}
separation = 0
coor_x = -230
coor_y = 0
initial_separation = 0
colors_sets = ["red", "green", "yellow", "blue"]

while not is_a_number_correct:
    check_amount_tortles = screen.textinput(
        "Write a number between 2 and 4",
        "How many competitors do you want to challenge?",
    )
    if check_amount_tortles is not None and check_amount_tortles.isdigit():
        number_tortles = int(check_amount_tortles)
        if 2 <= number_tortles <= 4:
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
                case _:
                    coor_y = -100
                    initial_separation = 80
                    break


for _ in range(number_tortles):
    turtles[f"turtle_{_}"] = Turtle()
    turtle = turtles[f"turtle_{_}"]
    turtle.shape("turtle")
    turtle.color(colors_sets[_])

# alf = Turtle()
# alf.color()


for turtle in turtles:
   
    any_turtle = turtles[turtle]

    any_turtle.penup()
    any_turtle.goto(x=coor_x, y=coor_y + separation)
    separation += initial_separation
    any_turtle.pendown()

# screen.title("Who wins?")
# user_bet = screen.textinput(
#     title=f"Make your bet",
#     prompt=f"Which turtle will win the race ?\nEnter a color:{colors}",
# )
# while user_bet not in colors:
#     screen.clear()
#     user_bet = screen.textinput(
#         title=f"Make your bet",
#         prompt=f"Which turtle will win the race ?\nEnter a color:{colors}",
#     )


screen.exitonclick()
