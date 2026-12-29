"""challenge"""

from turtle import Screen, Turtle
import random

screen = Screen()
tim = Turtle()
tim.shape("arrow")
tim.color("black")
step = 100
screen.colormode(255)

for i in range(3, 11):
    color1 = random.randint(0, 250)
    color2 = random.randint(0, 250)
    color3 = random.randint(0, 250)
    random_colors_line = (color1, color2, color3)
    tim.pencolor((random_colors_line))

    for x in range(i):
        tim.right(360 / i)
        tim.fd(step)
