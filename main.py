import random
import time
from operator import index
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

player = Player()
scoreboard = Scoreboard()

STARTING_CARS = 20
cars_pos_y = []
for i in range(-250, 275, 25):
    cars_pos_y.append(i)
cars_pos_x = []
for j in range(-275, 300, 25):
    cars_pos_x.append(j)
cars = []
for k in range(STARTING_CARS):
    car = CarManager((random.choice(cars_pos_x), random.choice(cars_pos_y)))
    cars.append(car)


screen.listen()
screen.onkeypress(player.move_up, 'Up')

game_speed = 0.1
game_is_on = True
while game_is_on:
    time.sleep(game_speed)
    screen.update()

    for car in cars:
        # Detect if a car makes it off-screen
        if car.xcor() < -290:
            car.hideturtle()
            cars.pop(cars.index(car))
            car = CarManager((300, random.choice(cars_pos_y)))
            cars.append(car)

        # Detect if player hits a car
        if car.xcor() > -25 and car.xcor() < 25 and car.distance(player) < 20:
            game_is_on = False
            scoreboard.game_over()

        car.move()

    #Detect player made it to the end
    if player.distance(0,300) < 20:
        player.reset()
        scoreboard.increase_score()
        game_speed *= 0.9

screen.exitonclick()


