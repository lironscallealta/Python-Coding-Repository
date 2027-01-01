from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

by_arrows = {"up": "Up", "down": "Down", "left": "Left", "right": "Right"}
by_keys = {"up": "w", "down": "s", "left": "a", "right": "d"}


def movement(arrows_or_keys: dict[str, str], speed: int):

    def move_forward():
        tim.fd(speed)    

    def move_backward():
        tim.back(speed)

    def move_right():
        tim.right(speed)

    def move_left():
        tim.left(speed)

    def clear():
        tim.clear()
        tim.hideturtle()
        tim.penup()
        tim.home()
        tim.pendown()
        tim.showturtle()

    screen.onkey(fun=move_forward, key=arrows_or_keys["up"])
    screen.onkey(fun=move_backward, key=arrows_or_keys["down"])
    screen.onkey(fun=move_left, key=arrows_or_keys["left"])
    screen.onkey(fun=move_right, key=arrows_or_keys["right"])
    screen.onkey(fun=clear, key= "space")


screen.listen()

move_speed = 10
movement(arrows_or_keys= by_keys, speed= move_speed)
screen.exitonclick()
