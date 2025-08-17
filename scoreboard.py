from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(0, 260)
        self.points = 0
        self.update_score()

    def score(self):
        self.points += 1
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.points}", align = "center", font=FONT)

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align = "center", font=FONT)
