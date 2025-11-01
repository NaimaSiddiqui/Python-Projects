from math import dist
import turtle
import random



WIDTH,HEIGHT=500,500
screen=turtle.Screen()
screen.setup(WIDTH,HEIGHT)
screen.title("TURTLE RACE")

# dotted finishing line
x=0
while(x<20):
  turtle.penup()
  turtle.setposition(200,x*20)
  turtle.pendown()
  # turtle.right(90)
  turtle.width(10)
  turtle.forward(10)
  x=x+1


tur1=turtle.Turtle(shape="turtle")
tur1.penup()
tur1.setposition(-200,50)
tur1.pendown()
tur1.color("red")

tur2=turtle.Turtle(shape="turtle")
tur2.penup()
tur2.setposition(-200,100)
tur2.pendown()
tur2.color("blue")

tur3=turtle.Turtle(shape="turtle")
tur3.penup()
tur3.setposition(-200,150)
tur3.pendown()
tur3.color("green")

tur4=turtle.Turtle(shape="turtle")
tur4.penup()
tur4.setposition(-200,200)
tur4.pendown()
tur4.color("brown")

       
n=0
while n<140:
  tur1.forward(random.randint(1,5))
  tur2.forward(random.randint(1,5))
  tur3.forward(random.randint(1,5))
  tur4.forward(random.randint(1,5))
  n=n+1
  


turtle.exitonclick()