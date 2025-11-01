import turtle  
t = turtle.Turtle()  
colors = ['red', 'blue', 'orange', 'green', 'black', 'brown', "purple", 
"lightblue",'pink','yellow']  
t.pensize(20)  
t.goto(0,150)  
t.right(90)  
t.color('gray')  
t.forward(300)  
t.pensize(3)  
t.penup()  
t.goto(0,150)  
t.pendown()  
t.begin_fill()  
for i in range(10):  
    t.color(colors[i%10])  
    t.forward(100)  
    t.right(120)  
    t.forward(20)  
    t.goto(0,150)  
    t.fillcolor('white')  
    t.left(84)  
t.end_fill()  
turtle.done() 