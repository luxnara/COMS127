#Yaren Congara                                        2-27-2026
#Lab Week 5 
#This code gives you table with arrenged squares that represents different shades or colors

import py5


def setup():

    py5.size(400, 400)
    py5.background(255)

   
    x = int(input("Enter number of squares horizontally (x): "))
    y = int(input("Enter number of squares vertically (y): "))
    s = int(input("Enter square size (s): "))


    py52DQuilt(x, y, s)


def py52DQuilt(x, y, s):

    for row in range(y):          
        for col in range(x):     

            
            square_x = col * s
            square_y = row * s

            
            r = (row * 40) % 256
            g = (col * 40) % 256
            b = ((row + col) * 25) % 256

            py5.fill(r, g, b)
            py5.rect(square_x, square_y, s, s)


if __name__ == "__main__":
    py5.run_sketch()