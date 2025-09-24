import os
from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0

        file_path = os.path.join(os.path.dirname(__file__), "data.txt")

        # als data.txt niet bestaat → maak 'm met waarde 0
        if not os.path.exists(file_path):
            with open(file_path, mode="w") as data:
                data.write("0")

        with open(file_path, mode="r") as data:
            scores = int(data.read())
            self.high_score = scores

        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} High Score: {self.high_score}", align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.score += 1
        self.update_scoreboard()

    def score_reset(self):
        file_path = os.path.join(os.path.dirname(__file__), "data.txt")
        if self.score > self.high_score:
            self.high_score = self.score
            with open(file_path, mode="w") as data:
                data.write(f"{self.high_score}")
        self.clear()
        self.score = 0
        self.update_scoreboard()
