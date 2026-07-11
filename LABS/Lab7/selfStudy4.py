# Name: Yaren Congara
# Date: March 28, 2026
# Lab #7 Self Study Hour 4
# Description: This program uses functions to calculate the area and perimeter of rectangles.
# Start Time: 8.30 PM
# End Time: 9:30 PM

def areaOfRectangle(length, width):
    return length * width


def rectanglePerimeter(length, width):
    return 2 * (length + width)


def main():
    userChoice = input("Would you like to calculate a rectangle? (yes/no): ")

    while userChoice == "yes":
        length = float(input("Enter the length: "))
        width = float(input("Enter the width: "))

        area = areaOfRectangle(length, width)
        perimeter = rectanglePerimeter(length, width)

        print("Area:", area)
        print("Perimeter:", perimeter)

        userChoice = input("Would you like to calculate another rectangle? (yes/no): ")


if __name__ == "__main__":
    main()
