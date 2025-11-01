import turtle 
import random 
 
win = turtle.Screen() 
win.screensize(400 , 400) 
win.bgcolor('Black') 
#creating ground 
ground = turtle.Turtle() 
ground.pencolor('White') 
ground.penup() 
ground.speed(0) 
ground.goto(-1000 , -150) 
ground.pendown() 
ground.begin_fill() 
ground.fillcolor('#CCFFFF') 
ground.forward(2000) 
ground.right(90) 
ground.forward(500) 
ground.right(90) 
ground.forward(2000) 
ground.right(90) 
ground.forward(500) 
ground.right(90) 
ground.end_fill() 
 
t = turtle.Turtle() 
t.speed(0) 
t.hideturtle() 
def draw_circle(color, radius, x, y): 
    t.penup() 
    t.fillcolor (color) 
    t.goto (x, y) 
    t.pendown() 
    t.begin_fill() 
    t.circle (radius) 
    t.end_fill() 
 

# Drawing snowman body 
draw_circle ("White", 30, 0, -40) 
draw_circle ("white", 40, 0, -100) 
draw_circle ("white", 50, 0, -150) 
# Drawing left eye 
draw_circle ("#ffffff", 2, -10, -10)  
# Drawing right eye 
draw_circle ("#ffffff", 2, 10, -10)  
# Drawing nose 
draw_circle ("#FF6600", 3, 0, -15)  
   
# Drawing buttons on 
draw_circle ("#ffffff", 2, 0, -35) 
draw_circle ("#ffffff", 2, 0, -45) 
draw_circle ("#ffffff", 2, 0, -65) 
draw_circle ("#ffffff", 2, 0, -75) 
draw_circle ("#ffffff", 2, 0, -85) 
 
snowballs =[]   
for i in range (15):   
  snow = turtle.Turtle() 
  snow.shape('circle') 
  snow.color('White') 
  snow.speed(0) 
  snow.penup() 
  snow.goto(-200, 250) 
  snow.pensize(0.5) 
  snowspeed = random.randint(1 , 5) 
  snowballs.append(snow)  
  
while True :  
  win.update() 
  for snow in snowballs: 
      snow.sety(snow.ycor() - snowspeed) 
      if snow.ycor() < -200: 
        snow.goto(random.randint(-300 , 300) , random.randint(300 , 600)) 
 
turtle.done() 