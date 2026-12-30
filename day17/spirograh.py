import random
import turtle as t

def random_color() -> tuple:
    screen.colormode(255)
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)


screen = t.Screen()
tim = t.Turtle()
tim.speed(1)
tim.pendown()
position_tim = tim.heading()
counter = 0

while True:
    tim.pencolor(random_color())
    screen.tracer(0)
    tim.circle(150)
    
    tim.setheading(position_tim + counter)
    counter += 5 
    screen.update()
    
screen.exitonclick()


