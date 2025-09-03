from turtle import Turtle, Screen
from turtle_details import My_Turtle

#create screen

screen = Screen()
screen.screensize(600,600)
screen.title("Crossing Capstone")
screen.tracer(0)


#create turtle
turtle = My_Turtle()


screen.update()
screen.exitonclick()