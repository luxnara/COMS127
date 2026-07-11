#Yaren Congara                                      2-13-2026
#Lab Week 3 - This calculates the area of a rectangle with using functions

def areaOfRectangle(base,height):
    #CITATION - URL:https://www.cuemath.com/measurement/area-of-rectangle/
    #CITATION - Author: cuemath
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    area = base * height
    return area

def main():
    
    b = float(input("What is the base:"))
    h = float(input("What is the height:"))
 
    area = areaOfRectangle(b,h)
    print(f"Area of the rectangle is {area:.2f}")

if __name__ == "__main__":
    main()




