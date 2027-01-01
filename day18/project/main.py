from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()
screen.setup(width=500, height=400)
colors = ["red", "blue", "green", "yellow"]
screen.title("Who wins?")

user_bet = screen.textinput(title=f"Make your bet", prompt=f"Which turtle will win the race ?\nEnter a color:{colors}")
while user_bet not in colors:
    screen.clear()
    user_bet = screen.textinput(title=f"Make your bet", prompt=f"Which turtle will win the race ?\nEnter a color:{colors}")




screen.exitonclick()