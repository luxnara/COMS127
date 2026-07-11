#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the current with using functions

def calculateCurrent(voltage, resistance):
    #CITATION - URL: https://www.rhopointcomponents.com/resources/engineering-calculators/ohms-law-calculator/
    #CITATION - Author: rhopointcomponent
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    current = voltage / resistance
    return current

def main():
    voltage = float(input("What is the voltage : "))
    resistance =float(input("What is the resistance : "))
    current = calculateCurrent(voltage, resistance)
    print(f"The current is: {current} ")

if __name__ == "__main__":
    main()
