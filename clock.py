import time
import turtle
import Clockarms

t = turtle.Turtle()
t.home()
t.penup()
t.goto(0,-100)
t.pendown()
t.begin_fill()
t.fillcolor('Light Green')
t.circle(100)
t.penup()
t.goto(0,0)
t.goto(0,-60)
t.pendown()
t.circle(60)
t.end_fill()
t.penup()
t.goto(0,0)
t.left(90)
for i in range (12):
 t.right(360/12)
 t.forward(85)
 t.write((i+1))
 t.goto(0,0)
Clockarms.hour_arm()
Clockarms.minute_arm()
t.pensize(1)

while True:
 #starttime =time.time()
 start= 1
 if start ==1:
    t.penup()
    t.goto(0,0)
    start=2
    t.right(6)
    t.pendown()
    t.forward(60)
    time.sleep(1)
    t.undo()
    t.penup()
    t.goto(0,0)

turtle.done()