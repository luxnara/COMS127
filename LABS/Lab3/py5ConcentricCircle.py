# Yaren Congara                                                                                                   Date: 02/13/2026
# Lab week 3 - This program uses the py5 library to draw a series of concentric circles centered at a user-specified (x, y) coordinate.
# The largest circle has radius r, and each subsequent circle decreases in size by a constant amount. 

import py5

def concentricCircles(r, x, y):
    
    radius = r

    for i in range(6):
        
        if i % 2 == 0:           #it gives red for even numbers and white for odd numbers
            py5.fill(255, 0, 0)      
        else:
            py5.fill(255, 255, 255)  
        
        py5.circle(x, y, radius * 2)  
        radius -= 15


def setup():
    py5.size(600, 600)
    py5.background(200)  
    
    
    r = int(input("Enter radius of largest circle: "))
    x = int(input("Enter x-coordinate of center: "))
    y = int(input("Enter y-coordinate of center: "))
    
    concentricCircles(r, x, y)


if __name__ == "__main__":
    py5.run_sketch()




