from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()



def move_forward():
    tim.fd(10)

def move_backward():
    tim.back(10)

def move_right():
    tim.right(10)

def move_left():
    tim.left(10)
    
    
    
screen.listen()
screen.onkey(fun=move_forward, key= "w")
# screen.onkey(fun=move_backward, key= "s")
# screen.onkey(fun=move_right, key= "d")
# screen.onkey(fun=move_left, key= "a")















screen.exitonclick()