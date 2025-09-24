from turtle import Turtle
import random
import Food

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        self.game_is_on = True

    def create_snake(self):
        for i in range(3):
            segment = Turtle("square")
            segment.color("white")
            segment.penup()
            segment.goto(x=-20 * i, y=0)
            self.segments.append(segment)

    def move(self):
        for i in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[i - 1].xcor()
            new_y = self.segments[i - 1].ycor()
            self.segments[i].goto(new_x, new_y)
        self.segments[0].forward(20)

    def grow(self):
        new_segment = Turtle("square")
        new_segment.color("white")
        new_segment.penup()
        self.segments.append(new_segment)

    def reset(self):
            self.segments.clear()
            self.create_snake()

    def check_collision(self, food):
        head = self.segments[0]
        if head.distance(food) < 15:
            return True  # Eten geraakt

        x = head.xcor()
        y = head.ycor()
        if abs(x) > 290 or abs(y) > 290:
            print("You collided with the wall!")
            self.game_is_on = False

        for segment in self.segments[1:]:
            if head.distance(segment) < 10:
                print("You bit yourself!")
                self.game_is_on =False

        return False

    def up(self):
        if self.segments[0].heading() != 270:
            self.segments[0].setheading(90)

    def down(self):
        if self.segments[0].heading() != 90:
            self.segments[0].setheading(270)

    def left(self):
        if self.segments[0].heading() != 0:
            self.segments[0].setheading(180)

    def right(self):
        if self.segments[0].heading() != 180:
            self.segments[0].setheading(0)