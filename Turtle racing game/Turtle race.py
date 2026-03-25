from turtle import Turtle , Screen
import random
race_on = False
screen = Screen()
screen.setup(800 , 500)
color = ["blue" , "green", "red", "orange", "yellow", "black","pink"]
y_axis=[0 , 50 , 100,150, -50, -100,-150]
all_turtles=[]
for turtle_index in range(0,7):
    jon=Turtle()
    jon.shape("turtle")
    jon.color(color[turtle_index])
    jon.penup()
    jon.goto(x=-400 , y=y_axis[turtle_index])
    all_turtles.append(jon)
user_bet=screen.textinput(title="Make your bet:", prompt= "Which turtle will win the race")
if user_bet:
    race_on = True
while race_on:
    for turtles in all_turtles:
        if turtles.xcor()>380:
            race_on=False
            winier = turtles.pencolor()
            if user_bet == winier:
                print(f"You won the bet the {winier} is the winner")
            else:
                print(f"You loose the bet the {winier} is the winner")
        speed = random.randint(0,15)
        turtles.forward(speed)
screen.exitonclick()