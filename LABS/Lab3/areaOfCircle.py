#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the area of a circle with using function

import math
def areaOfCircle(radius): 
    #CITATION - URL: https://www.calculatorsoup.com/calculators/geometry-plane/circle.php
    #CITATION - Author: calculatorsoup
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 04-02-2026
    area = math.pi * (radius ** 2)
    return area
     
def main():
    radius = float(input("What is the radius of the circle?: "))
    answer = areaOfCircle(radius)
    print(f"Area of the circle is: {answer}")


if __name__ == "__main__":
    main()
