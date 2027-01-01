import random
import turtle as t

screen = t.Screen()
tim = t.Turtle()
step = 40
counter = 5
pen_size = 1
pen_thinner = True


def random_color() -> tuple:
    screen.colormode(255)
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)


def random_direcction() -> int:
    directions = [0, 90, 180, 270]
    return random.choice(directions)


def random_shapes() -> str:
    shapes = ["turtle", "arrow", "circle", "classic", "square"]
    return random.choice(shapes)


def ramdow_walk() -> None:

    global pen_size, counter, pen_thinner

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


while True:

    tim.pencolor(random_color())
    tim.setheading(random_direcction())
    tim.shape(random_shapes())
    tim.fd(step)
    tim.pensize(pen_size)
    ramdow_walk()
