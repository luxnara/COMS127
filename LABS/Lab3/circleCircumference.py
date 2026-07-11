#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the circumference of a circle with using functions

import math

def circleCircumference(radius):
    #CITATION - URL: https://matheducators.stackexchange.com/questions/28148/what-is-the-simplest-formula-for-calculating-the-circumference-of-a-circle
    #CITATION - Author: matheducators
    #CITATION - Date Written/Posted:
    #CITATION - Date Accessed: 02-04-2026 
    circumference = math.pi * 2 * radius
    return circumference
    
def main(): 
    radius = float(input("What is the radius?: "))
    circumference = circleCircumference(radius)
    print(f"Circumference of the circle is: {circumference} ")

if __name__ == "__main__":
    main()