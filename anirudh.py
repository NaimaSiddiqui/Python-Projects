#Solution: 
import turtle  
t = turtle.Turtle() 
screen = turtle.Screen() 
screen.bgcolor('White') 
t.left(90) 
t.penup() 
t.backward(100) 
t.pendown() 
t.speed(300) 
t.pensize(3) 
t.color('brown') 
def tree(i): 
 if i<10:                    #return condition 
  t.pencolor('green') 
  t.circle(3) 
  t.pencolor('Brown') 
  return 
 else : 
  t.forward(i) 
  t.left(30) 
  tree(3*i/4)               #Recursion 
  t.right(60) 
  tree(3*i/4)               #Recursion 
  t.left(30) 
  t.backward(i) 
tree(60) 
turtle.done()