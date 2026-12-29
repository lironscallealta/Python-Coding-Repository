from turtle import Screen, Turtle
import heroes 

'''dash line'''
screen = Screen()
tim = Turtle()
tim.shape("arrow")
tim.color("black")

for x in range(4):
    for i in range(10):
        tim.fd(10)
        tim.up()
        tim.fd(10)
        tim.down()

    tim.right(90)





screen.exitonclick()


