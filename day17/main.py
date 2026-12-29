from turtle import Screen, Turtle
import heroes 

'''drawing a square'''
screen = Screen()
tim = Turtle()
tim.shape("arrow")
tim.color("black")
for times in range(4):
    tim.right(90)
    tim.fd(100)


screen.exitonclick()


