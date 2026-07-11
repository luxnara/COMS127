#Yaren Congara                                                   2-27-2026
#Lab 6
#This code creates an image

import py5
import random


def generate_instructions(steps):
    # U: Move the current drawing location UP on the canvas.
    # D: Move the current drawing location DOWN on the canvas.
    # L: Move the current drawing location LEFT on the canvas.
    # R: Move the current drawing location RIGHT on the canvas.
    # C: Draw a circle at the current drawing location on the canvas.
    # S: Draw a square at the current drawing location on the canvas.
    # P: Teleport the current drawing location to a new random location on the canvas.

    instr = ""

    for i in range(1, steps + 1):
        movement = random.choice(["U", "D", "L", "R"])
        instr += movement

        if i % 2 == 0:
            instr += "C"

        if i % 7 == 0:
            instr += "S"

        if i % 10 == 0:
            instr += "P"

    return instr


def setup():
    py5.size(600, 600)
    py5.background(255)
    py5.rect_mode(py5.CENTER)

    currentX = py5.width / 2
    currentY = py5.height / 2

    stepSize = 20
    shapeSize = 25

    instr = generate_instructions(200)

    print(instr)
    print(len(instr))

    for letter in instr:
        if letter == "U":
            currentY -= stepSize

        elif letter == "D":
            currentY += stepSize

        elif letter == "R":
            currentX += stepSize

        elif letter == "L":
            currentX -= stepSize

        elif letter == "C":
            py5.circle(currentX, currentY, shapeSize)

        elif letter == "S":
            py5.square(currentX, currentY, shapeSize)

        elif letter == "P":
            currentX = random.randint(0, py5.width)
            currentY = random.randint(0, py5.height)


if __name__ == "__main__":
    py5.run_sketch()