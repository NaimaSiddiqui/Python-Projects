import turtle
import random

screen=turtle.Screen()
screen.bgcolor("green")

snake=turtle.Turtle()
snake.shape("square")
snake.up()
snake.direction = 'stop'

fruit=turtle.Turtle()
fruit.up()
fruit.goto(random.randint(-200,200),random.randint(-200,200))
fruit.color("red")
fruit.shape("circle")

def snake_up():
    # if snake.direction != "down":
        snake.direction="up"

def snake_down():
        print("down called")
    # if snake.direction != "up":
        snake.direction="down"

def snake_left():
    # if snake.direction != "right":
        snake.direction="left"

def snake_right():
    # if snake.direction != "left":
        snake.direction="right"

def snake_move():
    # print(snake.direction)
    if snake.direction=="up":
        y=snake.ycor()
        snake.sety(y+10)
    if snake.direction=="down":
        y=snake.ycor()
        snake.sety(y-10)
    if snake.direction=="left":
        x=snake.xcor()
        snake.sety(x-10)
    if snake.direction=="right":
        x=snake.xcor()
        snake.sety(x+10)

screen.listen()
screen.onkeypress(snake_up,"Up")
screen.onkeypress(snake_down,"Down")
screen.onkeypress(snake_left,"Left")
screen.onkeypress(snake_right,"Right")

while True:
    screen.update()
    snake_move()

turtle.done()