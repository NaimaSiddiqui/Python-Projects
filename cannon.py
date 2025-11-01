import turtle
import random
import time

win=turtle.Screen()
win.title("Cannon shooting game")
win.bgcolor("black")
# win.tracer(0)
win.listen()


bullet=turtle.Turtle()
# bullet.shape("circle")
bullet.turtlesize(0.5)
bullet.color("red")
bullet.forward(50)
bullet.goto(-170,-130)
bullet.state="ready"

pen=turtle.Turtle()
pen.up()
pen.hideturtle()
pen.color("red")
pen.goto(130,-105)
f=("Courier",15,"normal")
pen.write("Socre: 0",align="center",font=f)

pen2=turtle.Turtle()
pen2.up()
pen2.hideturtle()
pen2.color("red")
pen2.goto(0,125)
f=("Courier",15,"normal")
pen2.write("Space to shoot, arrows for direction",align="center",font=f)

def shoot():
    bullet.state="fire"

def bullet_shot():
    bullet.fd(10)
    if bullet.ycor()<-105 or bullet.ycor()>150 or bullet.xcor() >200:
        bullet.goto(-160,-130)
        bullet.state="ready"

def turn_right():
    if bullet.state=="ready":
        bullet.rt(10)

def turn_left():
    if bullet.state=="ready":
        bullet.lt(10)


win.onkey(shoot,"space")
win.onkey(turn_left,"Left")
win.onkey(turn_right,"Right")

enemy_list=[]
colors=["blue","lime","yellow"]
game_over=False
score=0

while not game_over:
    win.update()
    # print(f"enemy:{len(enemy_list)}")
    if bullet.state=="fire":
        bullet_shot()

    delay=random.random()
    
    print(len(enemy_list))
    if (len(enemy_list)==0 or delay<0.1):
        print("enemy created")
        enemy=turtle.Turtle()
        enemy.shape("circle")
        enemy.turtlesize(1)
        enemy.color(random.choice(colors))
        enemy.up()
        enemy.goto(random.randint(250,600),random.randint(-20,140))
        enemy_list.append(enemy)
    for i in enemy_list:
        i.goto(i.xcor()-0.1,i.ycor())
        if i.xcor()<-200:
            i.goto(1000,1000) #hide off screen
            enemy_list.remove(i)
            game_over=True
            pen.goto(0,0)
            pen.clear()
            pen.write(f"Game Over\n Score:{score}",align="center",font=f)
            time.sleep(5)



        if (bullet.distance(i))<10:
            i.goto(-160,-130)
            bullet.state="ready"
            score+=1
            pen.clear()
            pen.write(f"Score: {score}",font=f)


turtle.done()