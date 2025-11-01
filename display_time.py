import turtle  
import datetime  
import pytz 
# IST = pytz.timezone('Asia/Kolkata') 
# IST = pytz.timezone('Europe/London') 
# IST = pytz.timezone('Australia/Sydney') 
IST= pytz.timezone('America/New_York')

now = datetime.datetime.now(IST) 
hour=now.hour 
print(hour)
t= turtle.Turtle() 
screen = turtle.Screen() 
t.pencolor('Red') 
t.penup() 
t.goto(-50,0) 
t.pendown() 
if hour > 0 and hour <12 : 
  t.write("GOOD MORNING") 
elif hour>12 and hour< 16 : 
  t.write("Good AFTERNOON") 
else : 
  t.write("GOOD EVENING") 
t.penup() 
t.goto(0 ,-30) 
t.pendown() 
t.pencolor('Green') 
t.write('Welcome to turito' , align = 'center' ,font=('comicsans' , 10 , 'normal')) 

turtle.exitonclick()