import turtle
import time

with open('file.txt' , 'r') as file :
 data = file.read()
 words = data.split()
 for word in words:
  print(word)

t1 = turtle.Turtle()
screen = turtle.Screen()
screen.bgcolor('Black')
t1.penup()
t1.pencolor('White')
t1.hideturtle()
t2= turtle.Turtle()
t2.penup()
t2.pencolor('Red')
t2.hideturtle()
count = 0
for word in words:
    count+=1
    screen.update()
    t1.goto(0,50)
    t1.pendown()
    t1.write(f'The word at position {count}' ,align='center' ,font=('Comicsans' , 10 , 'normal') ) 
    t2.penup()
    t2.goto(0 , 0)
    t2.pendown()
    t2.write( word , align= 'center' , font = ('Comicsans' , 10 , 'normal'))
    time.sleep(3)
    t1.undo()
    t2.undo()
turtle.done()

