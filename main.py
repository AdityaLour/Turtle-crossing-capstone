from turtle import Turtle, Screen
from player import Player
from car import Car
import time 

#create screen
screen = Screen()
screen.screensize(600,600)
screen.title("Crossing Capstone")
screen.tracer(0)


#create turtle
player = Player()

#Add cars
car_manager = Car()



screen.listen()
screen.onkey(player.go_up, "w")


game_is_on = True

while game_is_on:
    time.sleep(0.1)
    screen.update()
    
    car_manager.create_car()
    car_manager.move_car()
    
    for car in car_manager.all_cars:
        if car.distance(player) < 20 :
            game_is_on = False

    if player.is_at_finish_line():
        player.go_to_start()
        car_manager.level_up
        
        
screen.update()
screen.exitonclick()