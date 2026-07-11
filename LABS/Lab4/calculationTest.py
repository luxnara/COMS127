#Yaren Congara                                                               2-16-2026
#This is a little calculator that demonstrates some formulas

import myFinances
import myOhmsLaw
import myShapes
import myPhysics

def main():

    running = True 

    while running:

        print("=== Calculation Menu ===")
        print("1 - Shapes")
        print("2 - Physics")
        print("3 - Ohm's Law")
        print("4 - Finances")
        print("q - Quit")

        choice = input("Choose an option: ").lower()

       
        if choice == "q":
            running = False
            print("Goodbye!")

        
        elif choice == "1":
            print("\nShapes:")
            print("a - Area of Rectangle")
            print("b - Rectangle Perimeter")
            print("c - Area of Circle")
            print("d - Circle Circumference")

            s_choice = input("Select calculation: ").lower()

            if s_choice == "a":
                length = float(input("Length: "))
                width = float(input("Width: "))
                result = myShapes.areaOfRectangle(length, width)
                print("Result:", result)

            elif s_choice == "b":
                length = float(input("Length: "))
                width = float(input("Width: "))
                result = myShapes.rectanglePerimeter(length, width)
                print("Result:", result)

            elif s_choice == "c":
                radius = float(input("Radius: "))
                result = myShapes.areaOfCircle(radius)
                print("Result:", result)

            elif s_choice == "d":
                radius = float(input("Radius: "))
                result = myShapes.circleCircumference(radius)
                print("Result:", result)

            else:
                print("Invalid shape option.")

       
        elif choice == "2":
            print("\nPhysics:")
            print("a - Distance (Speed & Time)")
            print("b - Velocity (Acceleration & Time)")

            p_choice = input("Select calculation: ").lower()

            if p_choice == "a":
                speed = float(input("Speed: "))
                time = float(input("Time: "))
                result = myPhysics.distanceSpeedTime(speed, time)
                print("Result:", result)

            elif p_choice == "b":
                acceleration = float(input("Acceleration: "))
                time = float(input("Time: "))
                result = myPhysics.velocityAccelerationTime(acceleration, time)
                print("Result:", result)

            else:
                print("Invalid physics option.")


        elif choice == "3":
            print("\nOhm's Law:")
            print("a - Calculate Voltage")
            print("b - Calculate Resistance")
            print("c - Calculate Current")

            o_choice = input("Select calculation: ").lower()

            if o_choice == "a":
                current = float(input("Current: "))
                resistance = float(input("Resistance: "))
                result = myOhmsLaw.calculateVoltage(current, resistance)
                print("Result:", result)

            elif o_choice == "b":
                voltage = float(input("Voltage: "))
                current = float(input("Current: "))
                result = myOhmsLaw.calculateResistance(voltage, current)
                print("Result:", result)

            elif o_choice == "c":
                voltage = float(input("Voltage: "))
                resistance = float(input("Resistance: "))
                result = myOhmsLaw.calculateCurrent(voltage, resistance)
                print("Result:", result)

            else:
                print("Invalid Ohm's Law option.")

    
        elif choice == "4":
            print("\nFinances:")
            print("a - Annual Percentage Rate")
            print("b - Compound Amount")

            f_choice = input("Select calculation: ").lower()

            if f_choice == "a":
                principal = float(input("Principal: "))
                interest = float(input("Interest: "))
                result = myFinances.annualPercentageRate(principal, interest)
                print("Result:", result)

            elif f_choice == "b":
                principal = float(input("Principal: "))
                rate = float(input("Rate: "))
                time = float(input("Time: "))
                result = myFinances.compoundAmount(principal, rate, time)
                print("Result:", result)

            else:
                print("Invalid finance option.")

    
        else:
            print("Invalid menu choice.")


if __name__ == "__main__":
    main()
