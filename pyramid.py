import turtle
col=["red","orange","blue","green","lime","white"]
win=turtle.Screen()
win.screensize(450,450)
win.bgcolor("Black")

for i in range(0,50):
    print(i)
    turtle.color(col[i%6])
    for j in range(0,i):
        turtle.pendown()
        turtle.forward(10)
    turtle.penup()
    turtle.rt(120)


turtle.done()