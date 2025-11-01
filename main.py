import turtle

# Create screen
sc = turtle.Screen()
sc.bgcolor("green")
sc.title("Ping Pong Game")
sc.setup(width=500, height=500)

# create a bounding box
box = turtle.Turtle()
box.speed(20)
box.penup()
box.goto(-250,200)
box.color("red")
box.pendown()
box.pensize(5)
for i in range(4):
  box.forward(500)
  box.right(90)
# Left padldle
left_pad = turtle.Turtle()
left_pad.speed(0)
left_pad.shape("square")
left_pad.shapesize(stretch_wid=5, stretch_len=1)
left_pad.penup()
left_pad.goto(-210,0)

# right paddle
right_pad = turtle.Turtle()
right_pad.speed(0)
right_pad.shape("square")
right_pad.shapesize(stretch_wid=5, stretch_len=1)
right_pad.penup()
right_pad.goto(210,0)


# Ball of circle shape
ball = turtle.Turtle()
ball.speed(30)
ball.shape("circle")
ball.color("white")
ball.shapesize(stretch_wid=2, stretch_len=2)
ball.penup()
ball.goto(0,20)
ball.dx=2
ball.dy=2

# Initialize the score
left_player = 0
right_player = 0

# Displays the score
sketch = turtle.Turtle()
sketch.penup()
sketch.goto(-170,200)
sketch.pendown()
sketch.write(" Left_player:0 Right_player:0" ,align="center", font=("Sans",20,"normal"))
sketch.hideturtle()

def paddleaup():
  y = left_pad.ycor()
  if y<200:
    y = y+10
    left_pad.sety(y)
    


def paddleadown():
  y = left_pad.ycor()
  if y>-200:
    y = y-10
    left_pad.sety(y)
  
def paddlebup():
  y = right_pad.ycor()
  if y<200:
    y = y+10
    right_pad.sety(y)

def paddlebdown():
  y = right_pad.ycor()
  if y>-200:
    y = y-10
    right_pad.sety(y)


# Keyboard bindings
sc.listen()
sc.onkeypress(paddleaup, "w")
sc.onkeypress(paddleadown, "s")

sc.onkeypress(paddlebup, "Up")
sc.onkeypress(paddlebdown,"Down")


while True:
  sc.update()
  # move the ball
  ball.setx(ball.xcor()+ball.dx)
  ball.sety(ball.ycor()+ball.dy)

  # border checking
  if ball.ycor() > 190:
    ball.sety(190)
    ball.dy=ball.dy*-1

  if ball.ycor() < -190:
    ball.sety(-190)
    ball.dy=ball.dy*-1
    
  # if ball.xcor()>250:
  #   ball.goto(0,0)
  #   ball.dx=ball.dx*-1

  # if ball.xcor()<-250:
  #   ball.goto(0,0)
  #   ball.dx=ball.dx*-1

  # ball collission with the paddle
  if ball.xcor()<-210 and ball.ycor()<left_pad.ycor()+50 and ball.ycor()>left_pad.ycor()-50:
    ball.dx=ball.dx*-1

  if ball.xcor()>210 and ball.ycor()<right_pad.ycor()+50 and ball.ycor()>right_pad.ycor()-50:
    ball.dx=ball.dx*-1
 


turtle.done()