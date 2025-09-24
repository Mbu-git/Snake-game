from turtle import Screen
import time
from Snake import Snake
from Food import Food
from Scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

while True:
    score = Scoreboard()
    snake = Snake()
    food = Food()

    screen.listen()
    screen.onkey(snake.up, "Up")
    screen.onkey(snake.down, "Down")
    screen.onkey(snake.left, "Left")
    screen.onkey(snake.right, "Right")

    while snake.game_is_on:
        screen.update()
        time.sleep(0.1)
        snake.move()

        if snake.check_collision(food):
            food.refresh()
            snake.grow()
            score.increase_score()
            score.update_scoreboard()

    time.sleep(2)
    screen.clear()
    screen.bgcolor("black")
    screen.tracer(0)
    score.score_reset()
    score.update_scoreboard()
