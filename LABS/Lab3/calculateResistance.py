#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the resistance with using functions


def calculateResistance(voltage,current):
    #CITATION - URL: https://www.rhopointcomponents.com/resources/engineering-calculators/ohms-law-calculator/
    #CITATION - Author: rhopointcomponents
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    resistance = (voltage / current)
    return resistance
   
 
def main():
    voltage = float(input("What is the voltage?: "))
    current = float(input("What is the current?: "))
    resistance = calculateResistance(voltage,current)
    print(f" The resistance is: {resistance}")


if __name__ == "__main__":
    main()
