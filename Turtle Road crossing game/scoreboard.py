FONT = ("Courier", 24, "normal")
from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super(). __init__()
        self.hideturtle()
        self.color("black")
        self.penup()
        self.goto(-280,260)
        self.level =1
        self.write(f"Current Level:{self.level}", align="left", font=("Courier", 24, "normal"))
    def score_update(self):
        self.clear()
        self.level +=1
        self.write(f"Current Level:{self.level}", align="left", font=("Courier", 24, "normal"))
    def game_over(self):
        self. goto(40,20)
        self.write(f"Game Over\n Current Level was:{self.level}", align="center", font=("Courier",30 , "normal"))
