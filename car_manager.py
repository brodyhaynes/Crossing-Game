from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self, y_cor):
        super().__init__()
        self.penup()
        self.shape("square")
        self.shapesize(stretch_wid = 1, stretch_len = 2)
        self.color(random.choice(COLORS))
        self.y_cor = y_cor
        self.goto(320, y_cor)
        self.speed = MOVE_INCREMENT

    def move(self):
        self.goto(self.xcor() - self.speed, self.y_cor)

    def speed_up(self):
        self.speed *= 1.5