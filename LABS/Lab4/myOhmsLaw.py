def calculateVoltage(current, resistance):
    #CITATION - URL: https://www.rhopointcomponents.com/resources/engineering-calculators/ohms-law-calculator/
    #CITATION - Author: rhopointcomponents
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    voltage = resistance * current
    return voltage

def calculateCurrent(voltage, resistance):
    #CITATION - URL: https://www.rhopointcomponents.com/resources/engineering-calculators/ohms-law-calculator/
    #CITATION - Author: rhopointcomponent
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    current = voltage / resistance
    return current

def calculateResistance(voltage,current):
    #CITATION - URL: https://www.rhopointcomponents.com/resources/engineering-calculators/ohms-law-calculator/
    #CITATION - Author: rhopointcomponents
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    resistance = (voltage / current)
    return resistance