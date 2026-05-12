from turtle import Turtle
class scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0, 280)
        self.hideturtle()
        self.update_score()

    def update_score(self):
            self.write(f"SCORE={self.score}", align="center", font=("Arial", 12, "bold"))

    def increase_score(self):
        self.score+=1
        self.clear()
        self.update_score()

    def game_over(self):
        self.goto(0, 0)
        self.write("game_over", align="center", font=("Arial", 12, "bold"))

