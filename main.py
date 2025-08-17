import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
turtle = Player()
screen.listen()
screen.onkey(turtle.move, "Up")
scoreboard = Scoreboard()

game_is_on = True
loop_count = 0
cars = [CarManager(random.randint(-279, 260))]
while game_is_on:
    loop_count += 1
    time.sleep(0.1)
    if loop_count % 6 == 0:
        car = CarManager(random.randint(-270, 260))
        cars.append(car)
    for car in cars:
        car.move()
        if turtle.distance(car) < 20 and turtle.ycor() >= car.ycor() - 10:
            game_is_on = False
            scoreboard.game_over()
    if turtle.ycor() >= 280:
        turtle.goto((0, -280))
        scoreboard.score()
    screen.update()


screen.exitonclick()


