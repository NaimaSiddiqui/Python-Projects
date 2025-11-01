import turtle 
# creating window 
win = turtle.Screen() 
win.bgcolor('black') 
win.setup(400,400) 
# text turle 
text = turtle.Turtle() 
text.color('white') 
text.hideturtle() 
# spinner turtle 
s = turtle.Turtle() 
s.color('Yellow') 
s.hideturtle() 
s.width(15) 
state = {'turn' : 0} 
length = 50 
radius = 60 
def spinner(): 
 s.clear() 
 angle = state['turn'] / 10 
 s.right(angle) 
 s.forward(length) 
 #s.goto(angle, length) 
 s.dot(radius) 
 s.dot(50, 'red') 
 s.penup() 
 s.back(length) 
 s.pendown() 
 s.right(120) 
 s.forward(length) 
 s.dot(radius) 
 s.dot(20, 'red')  
 s.penup() 
 s.back(length) 
 s.pendown() 
 s.right(120) 
 s.forward(length) 
 s.dot(radius) 
 s.dot(20, 'red') 
 s.penup() 
 s.back(length) 
 s.pendown() 
 s.right(120) 
def animate(): 
 if state['turn']: 
  state['turn'] -= 1 
 spinner() 
 win.ontimer(animate, 20) 
def flick(): 
 state['turn'] += 40 
def stop(): 
 state['turn'] = 40 
# main function 
def main(): 
 text.penup() 
 text.goto(-130,-70) 
 text.pendown() 
 style = ('Courier',14,'italic') 
 text.write('Press SPACE to spin ', font=style) 
 s.penup() 
 s.goto(0,50) 
 s.pendown() 
 win.tracer(0) 
 win.onkey(flick, 'space') 
 win.onkey(stop, 'Escape') 
 win.listen() 
 animate() 
 turtle.done() 
main() 