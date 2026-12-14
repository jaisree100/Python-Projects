import random
import turtle

FINISH_X = 450
START_X = -450
TOP_Y = 90
SPACING = 60
COLORS = ["red", "blue", "green", "brown"]

screen = turtle.Screen()
screen.setup(width=1000, height=800)

refree = turtle.Turtle()
refree.speed(0)
refree.penup()
refree.hideturtle()

refree.goto(FINISH_X, 300)
refree.pendown()
refree.pensize(3)
refree.goto(FINISH_X, -300)
refree.penup()

refree.goto(FINISH_X, 310)
refree.write("FINISH", align="center", font=("Arial", 14, "bold"))

racers = []
for index, color in enumerate(COLORS):
  racer = turtle.Turtle()
  racer.shape("turtle")
  racer.color(color)
  racer.penup()
  racer.goto(START_X, TOP_Y - index * SPACING)
  racers.append(racer)

while True:
  for index, racer in enumerate(racers):
    racer.goto(START_X, TOP_Y - index * SPACING)

  winner_color = None
  while winner_color is None:
    for racer in racers:
      racer.forward(random.randint(1, 10))
      if racer.xcor() >= FINISH_X:
        winner_color = racer.pencolor()
        break

  refree.goto(0, 0)
  refree.color("black")
  refree.write(
      f"{winner_color.capitalize()} wins!",
      align="center",
      font=("Arial", 22, "bold"),
  )

  play_again = screen.textinput(
      title="Play Again?",
      prompt="Race again? Type 'yes' to play again or click Cancel to quit:",
  )
  if not play_again or play_again.strip().lower() != "yes":
    break

screen.bye()