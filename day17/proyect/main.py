from extrancting_color import list_outcome as colors
import turtle as t
import random as r
import time

# 10 x 10 canvas
# Dots 20 and space around 50

t.colormode(255)
screen = t.Screen()
screen.tracer(0)  # before get into bucle
tim = t.Turtle()
tim.penup()
tim.hideturtle()

initial_pos_x_and_y = -250
tim.setpos(initial_pos_x_and_y, initial_pos_x_and_y)

steps = 50
changing = 50  # stars from 50
counter = 0
counter_ = 0

while True:
    tim.dot(20, r.choice(colors))  
    tim.fd(steps)
    screen.update()
    time.sleep(0.2)

    counter += 1

    if counter == 10:
        counter = 0
        tim.setpos(initial_pos_x_and_y, initial_pos_x_and_y + changing)
        print(tim.pos())
        changing += steps
        counter_ += 1

    if counter_ == 10:
        break

screen.exitonclick()
