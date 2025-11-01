import turtle 
import random 
import time 
# Set up the screen 
wn = turtle.Screen() 
wn.bgcolor("black") 
wn.setup(width=400, height=300) 
wn.tracer(0) 
# Score 
score = 0 
# Health 
lives = 3 
# Player 
player = turtle.Turtle() 
player.speed(0) 
player.shape("square") 
player.color("yellow") 
player.penup() 
player.goto(0, -120) 
player.direction = "stop" 
green_balls = [] 
for i in range(5): 
    green_ball = turtle.Turtle() 
    green_ball.speed(0) 
    green_ball.shape("circle") 
    green_ball.color("light green") 
    green_ball.penup() 
    green_ball.goto(-100, 250) 
    green_ball_speed = 0.3 
    green_balls.append(green_ball) 
# redballs 
red_balls = [] 
for i in range(3): 
    red_ball = turtle.Turtle() 
    red_ball.speed(0) 
    red_ball.shape("circle") 
    red_ball.color("red") 
    red_ball.penup() 
    red_ball.goto(100, 250) 
    red_ball_speed = 0.3 
    red_balls.append(red_ball) 
# Pen 
pen = turtle.Turtle() 
pen.speed(0) 
pen.color("white") 
pen.penup() 
pen.hideturtle() 
pen.goto(0, 120) 
pen.write("Score: 0  Lives: 3", align="center", font=("Courier", 10, "normal")) 
# Functions 
def go_left(): 
  player.setx(player.xcor() - 10) 
  if player.xcor() < -190: 
    player.setx(-190) 
def go_right(): 
  player.setx(player.xcor() + 10) 
  if player.xcor() > 190: 
    player.setx(190)   
# Keyboard bindings 
wn.listen() 
wn.onkeypress(go_left, "Left") 
wn.onkeypress(go_right, "Right") 
# Main game loop 
while True: 
    wn.update() 
    for green_ball in green_balls: 
      green_ball.sety(green_ball.ycor() -green_ball_speed) 
      if green_ball.ycor() < -200: 
        green_ball.goto(random.randint(-150 , 150) , random.randint(300 , 600)) 
# Check for collisions 
      if player.distance(green_ball) < 20: 
        # Score increases 
        score += 10 
        # Show the score 
        pen.clear() 
        pen.write("Score: {}  Lives: {}".format(score, lives), align="center", font= ("Courier", 10, "normal")) 
        green_ball.goto(random.randint(-150 , 150) , random.randint(300 , 600)) 
    for red_ball in red_balls:   
      red_ball.sety(red_ball.ycor() - red_ball_speed) 
      if red_ball.ycor() < -200: 
            red_ball.goto(random.randint(-150, 150), random.randint(200, 500)) 
      if player.distance(red_ball) < 20: 
            # Score increases 
            score -= 10 
            lives -= 1 
            # Show the score 
            pen.clear() 
            pen.write("Score: {}  Lives: {}".format(score, lives), align="center", font=("Courier", 10 , 
"normal"))           
            time.sleep(1) 
            # Move the bad things back to the top 
            for red_ball in red_balls: 
                red_ball.goto(random.randint(-150, 150), random.randint(200, 500))       
    # Check for game over 
    if lives == 0: 
        pen.clear() 
        pen.write("Game Over! Score: {}".format(score), align="center", font=("Courier", 10, "normal")) 
        wn.update() 
        time.sleep(5) 
        score = 0 
        lives = 3 
        pen.clear() 
        pen.write("Score: {}  Lives: {}".format(score, lives), align="center", font=("Courier", 10, "normal")) 
 