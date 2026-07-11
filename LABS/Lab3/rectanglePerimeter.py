#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the perimeter of a rectangle with using functions


def rectanglePerimeter(lenght, width):
   #CITATION - URL: https://www.cuemath.com/measurement/perimeter-of-a-rectangle/
   #CITATION - Author: cuemath
   #CITATION - Date Written/Posted: n.d.
   #CITATION - Date Accessed: 02-04-2026
   perimeter = 2 * (lenght + width) 
   return perimeter

def main():
    lenght = float(input("What is the lenght?: "))
    width = float(input("What is the width?: "))
    perimeter = rectanglePerimeter(lenght, width)
    print(f"perimeter of the rectangle is: {perimeter}")

if __name__ == "__main__":
    main()