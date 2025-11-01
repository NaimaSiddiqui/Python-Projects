import time 
import turtle 
turtle.begin_poly() 
turtle.speed(0)   
turtle.left(50) 
turtle.forward(133) 
turtle.circle(50, 200) 
turtle.right(140) 
turtle.circle(50, 200) 
turtle.forward(133) 
 
turtle.end_poly() 
# get polygon 
heart = turtle.get_poly()  
 
# register shape with 
# name : new_shape 
# polygon : pairs 
turtle.register_shape("heart",heart) 
turtle.clearscreen() 
 
win = turtle.Screen() 
win.screensize(300 , 300) 
win.bgcolor('Black') 
 
t = turtle.Turtle() 
t.speed(0) 
t.shape('heart') 
t.penup() 
t.goto(0 , 50) 
t.pendown() 
t.left(90) 
t.color('red') 
 
box = turtle.Turtle() 
box.hideturtle() 
box.pensize(5) 
box.pencolor('white') 
box.penup() 
box.speed(0) 
box.goto(-150 , 0) 
box.pendown() 
for i in range(2): 
  box.forward(300) 
  box.right(90) 
  box.forward(100) 
  box.right(90) 
 
 
pen = turtle.Turtle() 
pen.hideturtle() 
pen.pencolor('Lime') 
pen.penup() 
pen.goto(0 , 10) 
pen.pendown() 
pen.write('Heartbeat Monitor' , align = 'center' , font=('Courier' , 10 )) 
 
line = turtle.Turtle() 
line.speed(0) 
line.hideturtle() 
line.pencolor('Lime') 
 
def beat(line): 
  line.penup() 
  line.goto(-150, -50) 
  line.pendown() 
  line.forward(120) 
  line.left(70) 
  line.forward(10) 
  line.right(150) 
  line.forward(40) 
  line.left(160) 
  line.forward(70) 
  line.right(150) 
  line.forward(65) 
  line.left(140)   
  line.forward(25) 
  line.right(70) 
  line.forward(120) 
 
def norm(line): 
  line.penup() 
  line.goto(-150, -50) 
  line.pendown() 
  line.forward(300) 
  line.penup() 
  line.goto(-150 , 50) 
 
count = 0 
while True: 
  win.update() 
  if count == 0 : 
    line.clear() 
    t.turtlesize(0.3) 
    norm(line) 
    count=1 
  else: 
    line.clear() 
    for i in range(2): 
      t.turtlesize(0.4) 
      time.sleep(0.5) 
      t.turtlesize(0.6) 
    t.turtlesize(0.4) 
    beat(line) 
    count=0 
 
  time.sleep(1) 
 