'''Just messing around with Python libraries and how to implement them'''
from turtle import Turtle, Screen

rod = Turtle()
rod.shape("turtle")
rod.color()
rod.forward(100)

my_screen = Screen()
print(my_screen.canvheight)
print(my_screen.canvwidth)
my_screen.exitonclick()