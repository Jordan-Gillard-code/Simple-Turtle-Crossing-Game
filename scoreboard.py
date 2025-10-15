from turtle import Turtle

FONT = ("Courier", 24, "bold")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 0
        self.hideturtle()
        self.penup()
        self.goto(-200, 250)
        self.print_score()

    def print_score(self):
        self.write(f'Level: {self.level}', align='center', font=FONT)


    def increase_score(self):
        self.level += 1
        self.clear()
        self.print_score()

    def game_over(self):
        self.hideturtle()
        self.penup()
        self.goto(0,0)
        self.write('Game Over', align='center', font=('Courier', 18, 'bold'))
