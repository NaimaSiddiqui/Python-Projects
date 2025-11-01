import turtle
import time
colset={"red","orange","blue","green","lime","yellow"}
win=turtle.Screen()
win.screensize(450,450)
win.bgcolor("Black")

box=turtle.Turtle()
box.speed(0)
box.pensize(5)
box.pencolor("white")
box.penup()
box.goto(-100,-100)
box.pendown()
for i in range(4):
    box.forward(200)
    box.left(90)
pen=turtle.Turtle()
pen.hideturtle()
pen.pencolor("white")
pen.penup()
pen.goto(0,120)
pen.pendown()

def turt(c):
    t=turtle.Turtle()
    t.shape("square")
    t.speed(0)
    t.color(c)
    t.turtlesize(9.5)
    t.goto(0,0)

for x in colset:
    pen.undo()
    pen.write(f"Color is: {x}",align="center",font=("Courier",15))
    turt(f"{x}")
    time.sleep(2)
turtle.exit()

turtle.done()