import turtle

screen=turtle.Screen()
screen.title("Pong")
screen.bgcolor("Black")
screen.setup(width=800,height=600)
screen.tracer(0)

left_paddle=turtle.Turtle()
left_paddle.speed(0)
left_paddle.shape("square")
left_paddle.color("white")
left_paddle.shapesize(stretch_wid=5, stretch_len=1)
left_paddle.penup()
left_paddle.goto(-350, 0)

right_paddle=turtle.Turtle()
right_paddle.speed(0)   
right_paddle.shape("square")
right_paddle.color("white")
right_paddle.shapesize(stretch_wid=5, stretch_len=1)
right_paddle.penup()
right_paddle.goto(350, 0)

ball=turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()    
ball.goto(0, 0)
ball.dx=0.25
ball.dy=0.25

score_a=0
score_b=0

scoreboard=turtle.Turtle()
scoreboard.speed(0)
scoreboard.color("white")
scoreboard.penup()
scoreboard.hideturtle()
scoreboard.goto(0, 260)

def update_scoreboard():
    scoreboard.clear()
    scoreboard.write(
        f"Player A:{score_a}  Player B:{score_b}",
        align="center",
        font=("Courier", 24, "normal")
    )
update_scoreboard()

def move_left_up():
    y=left_paddle.ycor()
    if y<240:
        left_paddle.sety(y+25)
def move_left_down():
    y=left_paddle.ycor()
    if y>-240:
        left_paddle.sety(y-25)
def move_right_up():
    y=right_paddle.ycor()
    if y<240:
        right_paddle.sety(y+25)
def move_right_down():
    y=right_paddle.ycor()
    if y>-240:
        right_paddle.sety(y-25)

screen.listen()
screen.onkeypress(move_left_up,"w")
screen.onkeypress(move_left_down,"s")
screen.onkeypress(move_right_up,"Up")
screen.onkeypress(move_right_down,"Down")

while True:
    screen.update()

    ball.setx(ball.xcor()+ball.dx)
    ball.sety(ball.ycor()+ball.dy)

    if ball.ycor()>290:
        ball.sety(290)
        ball.dy*=-1
    elif ball.ycor()<-290:
        ball.sety(-290)
        ball.dy*=-1

    if(340<ball.xcor()<350) and (right_paddle.ycor()-50 < ball.ycor() < right_paddle.ycor()+50):
        ball.setx(-340)
        ball.dx*=-1
    if (-350 <ball.xcor()<-340) and (left_paddle.ycor()-50 < ball.ycor() < left_paddle.ycor()+50):
        ball.setx(-340)
        ball.dx*=-1

    if ball.xcor()>390:
        score_a+=1
        update_scoreboard()
        ball.goto(0,0)
        ball.dx*=-1
    if ball.xcor()<-390:
        score_b+=1
        update_scoreboard()
        ball.goto(0,0)
        ball.dx*=-1

                
turtle.done()