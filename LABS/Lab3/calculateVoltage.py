#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the voltage with using functions


def calculateVoltage(current, resistance):
    #CITATION - URL: https://www.rhopointcomponents.com/resources/engineering-calculators/ohms-law-calculator/
    #CITATION - Author: rhopointcomponents
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    voltage = resistance * current
    return voltage

def main():
    current = float(input("What is the current?: "))
    resistance = float(input("What is the resistance?: "))
    voltage = calculateVoltage(current, resistance)
    print(f"The voltage is {voltage}")

if __name__ == "__main__":
    main()