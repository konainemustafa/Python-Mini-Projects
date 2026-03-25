from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 15

class CarManager:
    def __init__(self):
        self.cars = []

    def create_car(self):
        new_car = Turtle("square")
        new_car.penup()
        new_car.shapesize(1,2)
        new_car.color(random.choice(COLORS))
        new_car.goto(300, random.choice(range(-240, 230, 30)))
        new_car.setheading(180)
        self.cars.append(new_car)
        self.speed = 5

    def move(self):
        for car in self.cars:
            car.forward(10)
    
    def increase_speed(self):
        self.speed += 2
       

        

        


