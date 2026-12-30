"""challenge"""

from turtle import Screen, Turtle, right, left, forward, backward
import random

screen = Screen()
tim = Turtle()
tim.shape("classic")
tim.color("black")
step = 40
screen.colormode(255)
pen_size = 1
pen_thinner = True

directions = [0, 90, 180, 270]
shapes = ["turtle", "arrow", "circle", "classic", "square"]
counter = 5
while True:
    color1 = random.randint(0, 250)
    color2 = random.randint(0, 250)
    color3 = random.randint(0, 250)
    random_colors_line = (color1, color2, color3)
    tim.pencolor((random_colors_line))
    tim.setheading(random.choice(directions))
    tim.shape(random.choice(shapes))

    tim.fd(step)
    tim.pensize(pen_size)
    if pen_size == 10 or (not pen_thinner and not pen_size == 1):
        pen_size -= 1
        pen_thinner = False
        counter += 1
        tim.speed(counter)

    elif pen_thinner or pen_size == 1:
        pen_size += 1
        pen_thinner = True
        counter -= 1
        tim.speed(counter)
    print(counter)
