import turtle
colors=["Black","Red","blue","green","yellow"]
screen=turtle.Screen()
screen.screensize(400,400)
t=turtle.Turtle()
t.speed(-1)
index=0
t.color(colors[index])
t.pencolor(colors[index])
pen=turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.speed(0)
pen.goto(0,100)
pen.write("Arrows up and down to change color\n Mouse right click to clear the screen",align="center")
def colup():
    global colors
    global index
    if index >=len(colors)-1:
        index=len(colors)-1
    else:
        index+=1
    t.pencolor(colors[index])
    t.color(colors[index])

def coldown():
    global colors
    global index
    if index <=0:
        index=0
    else:
        index-=1
    t.pencolor(colors[index])
    t.color(colors[index])

def dragging(x,y):
    t.ondrag(None)
    t.setheading(t.towards(x,y))
    t.goto(x,y)
    t.ondrag(dragging)

def clickRight(x,y):
    t.clear()

def clickLeft(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()

screen.listen()
screen.onkeypress(colup,"Up")
screen.onkeypress(coldown,"Down")

turtle.listen()
t.ondrag(dragging)
turtle.onscreenclick(clickRight,3)
turtle.onscreenclick(clickLeft,1)
screen.mainloop()

import turtle 
import random 
  
# global colors 
col = ['red', 'yellow', 'green', 'blue', 
       'white', 'black', 'orange', 'pink'] 
  
# method to call on screen click 
  
  
def fxn(x, y): 
    global col 
    print(x,y)
    ind = random.randint(0, 7)      
    # set screen color randomly 
    sc.bgcolor(col[ind])  
# set screen 
sc = turtle.Screen() 
sc.setup(400, 300)  
# call method on screen click 
turtle.onscreenclick(fxn)
turtle.done()

import turtle
import random
col=["red","yellow","blue","green"]
sc=turtle.Screen()
sc.setup(400,400)

def fun(x,y):
    print(x,y)
    sc.bgcolor(col[random.randint(0,3)])

turtle.onscreenclick(fun)
turtle.done()





















