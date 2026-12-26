from turtle import Turtle, Screen
from prettytable import PrettyTable


# rod = Turtle()
# rod.shape("turtle")
# rod.color()
# rod.forward(100)

# my_screen = Screen()
# print(my_screen.canvheight)
# print(my_screen.canvwidth)
# my_screen.exitonclick()

table = PrettyTable()
table.add_column("Kubrick's film", ["2001: A Space Odyssey", "Clockwork Orange", "The Shining", "Full Metal Jacket", "Eyes Wide Shut"])

print(table)