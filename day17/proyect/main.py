from extrancting_color import list_outcome as colors
import turtle as t
import random as r
import time

# 10 x 10 canvas
# Dots 20 and space around 50


steps = 50
dots = 20


def hirst_painting(separation: int, size_dots: int) -> None:

    t.colormode(255)
    screen = t.Screen()
    screen.tracer(0)  # before get into bucle
    tim = t.Turtle()
    tim.penup()
    tim.hideturtle()

    initial_pos_x_and_y = -250
    tim.setpos(initial_pos_x_and_y, initial_pos_x_and_y)

    changing = 50  # stars from 50
    counter = 0
    counter_ = 0
    while True:

        tim.dot(size_dots, r.choice(colors))
        tim.fd(separation)
        screen.update()
        time.sleep(0.2)

        counter += 1

        if counter == 10:
            counter = 0
            tim.setpos(initial_pos_x_and_y, initial_pos_x_and_y + changing)
            print(tim.pos())
            changing += separation
            counter_ += 1

        if counter_ == 10:
            break

    screen.exitonclick()


hirst_painting(separation=steps, size_dots=dots)
