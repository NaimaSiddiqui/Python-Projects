import time
import turtle

turtle.begin_poly()
turtle.speed(0)
turtle.left(50)
turtle.fd(130)
turtle.circle(50,200)
turtle.right(140)
turtle.circle(50,200)

turtle.fd(130)
turtle.end_poly()

heart=turtle.get_poly()
turtle.register_shape("heart",heart)
turtle.clearscreen()

win=turtle.Screen()
win.screensize(300,300)
win.bgcolor("black")
t=turtle.Turtle()
# t.speed(0)
t.shape("heart")
t.penup()
t.goto(0,50)
t.pendown()
t.left(90)
t.color("red")

line=turtle.Turtle()
line.speed(0)
line.hideturtle()
line.pencolor("lime")

def beat(line):
    line.penup()
    line.goto(-150,-150)
    line.pendown()
    line.fd(120)
    line.left(70)


turtle.done()