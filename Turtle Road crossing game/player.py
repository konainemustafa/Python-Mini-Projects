from turtle import Turtle

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 20
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.hideturtle()
        self.color("Green")
        self.penup()
        self.goto(STARTING_POSITION)
        self.showturtle()
    def move(self):
        self.setheading(90)
        self.forward(MOVE_DISTANCE)  
    def move2(self):
        self.setheading(270)
        self.forward(20)  
    def level(self):

        self.goto(STARTING_POSITION)

