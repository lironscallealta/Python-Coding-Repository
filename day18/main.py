from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()



def move_forward():
    tim.fd(10)
    
    
    
screen.listen()
screen.onkey(fun=move_forward, key= "a")















screen.exitonclick()