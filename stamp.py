import turtle 
stamp=turtle.Turtle() 
Wind=turtle.Screen() 
Wind.bgcolor("lightblue") 
stamp.shape("turtle") 
stamp.speed(0)
i=0 
while i<360: 
  stamp.pencolor("red") 
  stamp.width(4) 
  stamp.forward(i+5) 
  stamp.left(128) 
  stamp.pencolor("pink") 
  stamp.width(2) 
  stamp.forward(i+1) 
  stamp.left(56) 
  i+=1