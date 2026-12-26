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
table.add_column(
    "Kubrick's film",
    [
        "2001: A Space Odyssey",
        "Clockwork Orange",
        "The Shining",
        "Full Metal Jacket",
        "Eyes Wide Shut",
    ],
)
table.add_column("Year", [1968, 1971, 1980, 1987, 1999])
table.add_column("IMDb Rating (1/10)", [8.3, 8.2, 8.4, 8.2, 7.5])
table.add_column(
    "Genre", ["Sci-Fi", "Crime / Sci-Fi", "Horror", "War / Drama", "Mystery / Thriller"]
)
table.add_column(
    "Main actors",
    [
        "Keir Dullea",
        "Malcolm McDowell",
        "Jack Nicholson",
        "Matthew Modine",
        "Tom Cruise",
    ],
)
table.align = "l"
#AlignType: TypeAlias = Literal["l", "c", "r"]
print(table)
