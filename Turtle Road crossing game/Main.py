import time
from turtle import Turtle , Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random
cars=[]

player = Player()
car_manager = CarManager()
score_board = Scoreboard()
screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()
screen.onkey(player.move, "w")
screen.onkey(player.move2, "s")



game_is_on = True
while game_is_on:
    time.sleep(0.00001)
    screen.update()
    car_manager.move()
    if player.ycor() >=300:
        player.level()
        car_manager.increase_speed()
        score_board.score_update()

    if random.randint(1, 4) == 1:
        car_manager.create_car()
    for cars in car_manager.cars:
        if cars.distance(player) < 20:
            if abs(player.ycor() - cars.ycor()) < 15:
                if player.xcor() < cars.xcor() < player.xcor() + 20:
                    score_board.game_over()
                    game_is_on = False
    for cars in car_manager.cars[:]:
        if cars.xcor()>320:
            cars.hideturtle()
            cars.remove(cars)


screen.exitonclick()