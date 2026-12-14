import turtle

screen=turtle.Screen()
screen.title("Turtle Pattern and Painting")
screen.bgcolor("white")
screen.setup(width=900,height=700)

pen=turtle.Turtle()
pen.speed(0)
pen.shape("turtle")
pen.pensize(2)
pen.color("black")

colors={"1":"black","2":"red","3":"blue","4":"green","5":"purple","6":"orange","7":"yellow","8":"brown","9":"pink"}

def set_color(color_name):
    pen.color(color_name)
    print(f"Color changed to :{color_name}")

def move_up():
    pen.setheading(90)
    pen.forward(20)
def move_down():
    pen.setheading(270)
    pen.forward(20)
def move_left():
    pen.setheading(180)
    pen.forward(20)
def move_right():
    pen.setheading(0)
    pen.forward(20)

def jump_click(x,y):
    pen.penup()
    pen.goto(x,y)
    pen.pendown()
    pen.stamp()

def toggle_pen():
    if pen.isdown():
        pen.penup()
        print("Pen lifted (move without drawing)")
    else:
        pen.pendown()
        print("Pen lowered (drawing enabled)")
def clear_canvas():
    pen.clear()
    pen.penup()
    pen.home()
    pen.pendown()

screen.listen()
for key,color_name in colors.items():
    screen.onkey(lambda c=color_name:set_color(c),key)

screen.onkey(move_up,"Up")
screen.onkey(move_down,"Down")
screen.onkey(move_left,"Left")
screen.onkey(move_right,"Right")
screen.onkey(toggle_pen,"space")
screen.onkey(clear_canvas,"c")

screen.onclick(jump_click)
screen.mainloop()
