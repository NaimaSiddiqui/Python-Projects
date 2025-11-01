import turtle


s1={"red","Purple","Blue","Lime","Yellow","Black","Magenta","Lavender","Tan"}
s2={"Red","Cyan","Blue","Lime","Yellow","Pink","Brown","Indigo","Magenta"}
win=turtle.Screen()
win.screensize(450,450)
win.bgcolor("Black")
win.tracer(0)

pen=turtle.Turtle()
pen.pencolor("White")
f=("Courier",11)

pen.goto(-130,-95)
pen.write("SET 1",align="center",font=f)
pen.goto(20,-95)
pen.write("SET 2",align="center",font=f)
pen.goto(170,-95)
pen.write("COMMON COLORS",align="center",font=f)

def box(t,x,y,c):
    t.speed()
    t.hideturtle()
    t.penup()
    t.pencolor("white")
    t.goto(x,y)
    t.pendown()
    t.fillcolor(c)
    t.begin_fill()
    for i in range(2):
        t.fd(30)
        t.left(90)
        t.fd(10)
        t.left(90)
    t.end_fill()
    t.penup()

a=turtle.Turtle()
b=turtle.Turtle()
c=turtle.Turtle()
x=-150
y=-70
for color in s1:
    box(a,x,y,color)
    print(color)
    y+=15

x=0
y=-70
for color in s2:
    box(b,x,y,color)
    print(color)
    y+=15

common=s1&s2
x=150
y=-70
for color in common:
    box(c,x,y,color)
    print(color)
    y+=15

turtle.exitonclick()