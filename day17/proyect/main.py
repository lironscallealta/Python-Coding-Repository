from extrancting_color import list_outcome as colors


def hirst_painting(
    space_between: int, size_dots: int, color_palette: list[tuple], canva_size: tuple[int, int]
) -> None:
    import time
    import random as r
    import turtle as t

    # 10 x 10 canvas
    # Dots 20 and space around 50

    t.colormode(255)
    screen = t.Screen()
    screen.tracer(0)  # before get into bucle
    screen.setup(*canva_size)
    tim = t.Turtle()
    tim.speed(0)
    tim.penup()
    tim.hideturtle()

    initial_pos_x_and_y = -350
    tim.setpos(initial_pos_x_and_y, initial_pos_x_and_y)

    changing = space_between  # stars from 50
    counter = 0
    counter_ = 0
    while True:

        tim.dot(size_dots, r.choice(color_palette))
        tim.fd(space_between)
        screen.update()
        time.sleep(0.2)

        counter += 1

        if counter == 10:
            counter = 0
            tim.setpos(initial_pos_x_and_y, initial_pos_x_and_y + changing)
            print(tim.pos())
            changing += space_between
            counter_ += 1

        if counter_ == 10:
            break

    screen.exitonclick()


steps = 80
dots = 40
size = (1000,1000)
hirst_painting(space_between=steps, size_dots=dots, color_palette=colors, canva_size=size)
