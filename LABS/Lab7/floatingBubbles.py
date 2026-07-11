#Yaren Congara
# 03/26/2026
# Lab #7
# This program creates an animation of bubbles floating upward in water.

import py5
import random

bubbleX = []
bubbleY = []


def setup():
    py5.size(600, 400)

    for i in range(20):
        bubbleX.append(random.randint(0, 600))
        bubbleY.append(random.randint(0, 400))


def draw():
    py5.background(0, 0, 120)

    for i in range(len(bubbleX)):
        py5.fill(173, 216, 230)
        py5.circle(bubbleX[i], bubbleY[i], 20)

        bubbleY[i] = bubbleY[i] - 2

        if bubbleY[i] < 0:
            bubbleY[i] = 400
            bubbleX[i] = random.randint(0, 600)


if __name__ == "__main__":
    py5.run_sketch()