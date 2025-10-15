from turtle import Turtle
import random
from venv import create

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):

    def __init__(self, position):
        super().__init__()
        self.create_new_car(position)


    def create_new_car(self, position):
        self.shape('square')
        self.color(random.choice(COLORS))
        self.shapesize(stretch_len=2, stretch_wid=1)
        self.penup()
        self.goto(position)

    def move(self):
        new_x = self.xcor() - STARTING_MOVE_DISTANCE
        new_y = self.ycor()
        self.goto(new_x, new_y)