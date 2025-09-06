import turtle as t
import random

t.colormode(255)
tim = t.Turtle()
tim.speed("fastest")
tim.penup()
tim.hideturtle()

color_list = [
    (239, 243, 246), (244, 238, 243), (240, 246, 242), (230, 238, 244),
    (211, 153, 98), (124, 169, 192), (31, 106, 157), (198, 133, 153),
    (158, 58, 84), (125, 175, 156), (240, 214, 87), (189, 73, 37),
    (28, 132, 82), (184, 150, 47), (88, 104, 191), (87, 157, 91),
    (132, 38, 34), (41, 162, 199), (215, 86, 61), (148, 35, 55),
    (57, 19, 33), (224, 175, 188), (16, 47, 80), (47, 172, 117),
    (39, 40, 83), (176, 187, 213), (236, 171, 162), (159, 203, 219),
    (18, 97, 63), (152, 206, 190)
]

tim.setheading(225)
tim.forward(300)
tim.setheading(0)

number_of_dots = 100

for dot_count in range(1, number_of_dots + 1):
    tim.dot(20, random.choice(color_list))
    tim.forward(50)

    if dot_count % 10 == 0:
        tim.setheading(90)
        tim.forward(50)
        tim.setheading(180)
        tim.forward(500)
        tim.setheading(0)

screen = t.Screen()
screen.exitonclick()
