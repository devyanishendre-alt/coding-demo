import turtle 
import random
import time

#screen setup
wn = turtle.Screen()
wn.title("Catch the Turtle Game")
wn.bgcolor("lightblue")
wn.setup(width=600, height=600)

#score
score=0
timer=30
game_over=False

#turtle setup
catcher = turtle.Turtle()
catcher.shape("turtle")
catcher.color("green")
catcher.penup()
catcher.speed(0)
catcher.hideturtle()

#score display
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.penup()
score_writer.goto(-200, 260)
score_writer.write(f"Time: {timer}", font=("Courier",24,"bold"))

# Timer writer
timer_writer = turtle.Turtle()
timer_writer.hideturtle()
timer_writer.color("red")
timer_writer.penup()
timer_writer.goto(0,260)

# Function to update score
def update_score(x,y):
    global score
    if not game_over:
        score += 1
        score_writer.clear()
        score_writer.write(f"Score: {score}", font=("Courier",24,"bold"))
        move_turtle()

# Move turtle to random position
def move_turtle():
    x = random.randint(-250,250)
    y = random.randint(-250,250)
    catcher.goto(x,y)

# Countdown timer
def countdown():
    global timer , game_over
    if timer > 0:
        timer_writer.clear()
        timer_writer.write(f"Time:{timer}",font=("courier",24,"bold"))
        timer -= 1
        wn.ontimer(countdown, 1000)
    else:
        game_over = True
        catcher.hideturtle()
        timer_writer.clear()
        timer_writer.goto(0,0)
        timer_writer.write("TIME UP!", align="center", font=("Courier",36,"bold"))
        score_writer.goto(0,-40)
        score_writer.write(f"Final Score:{score}",align="center",font=("courier",28,"bold"))

# Game start
catcher.showturtle()
move_turtle()
catcher.onclick(update_score)
countdown()

# Keep window open
wn.mainloop()


    