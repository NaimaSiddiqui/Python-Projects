
import turtle
t= turtle.Turtle()

def hour_arm():
 t.penup()
 t.goto(0,0)
 t.left(150)
 t.pendown()
 t.pensize(5)
 t.forward(40)

def minute_arm():
 t.penup()
 t.goto(0,0)
 t.pendown()
 t.right(90)
 t.pensize(3)
 t.forward(80)

 