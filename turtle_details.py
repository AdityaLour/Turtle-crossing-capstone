from turtle import Turtle

class My_Turtle(Turtle):
     def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(0,-295)
        self.left(90)
        