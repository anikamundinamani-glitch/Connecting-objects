import pgzrun
import random

HEIGHT = 500
WIDTH = 1000

num_balls = 7
balls = []

def create_balls():
    for i in range(0, num_balls):
        ball = Actor("volleyball")
        ball.pos = (random.randint(20, 980), random.randint(20, 480))
        balls.append(ball)

create_balls()

def draw():
    screen.clear()
    for ball in balls:
        ball.draw()

pgzrun.go()