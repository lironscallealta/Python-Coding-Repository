from extrancting_color import list_outcome as colors
import turtle as t
import random as r
import time
# 10 x 10 canva
# Dots 20 and space arround 50

screen = t.Screen()
tim = t.Turtle()
t.hideturtle()
tim.shape("circle")
tim.shapesize(2, 2)
tim.penup()
t.colormode(255)
screen.screensize(10, 10)
steps = 50
tim.speed(1)

tim.setpos(-250,-250)



while True:
    tim.color(r.choice(colors))   
    tim.forward(steps)
    time.sleep(0.2)
    screen.tracer(0)
    screen.update()
    
    

screen.exitonclick()





tim.color(r.choice(colors))