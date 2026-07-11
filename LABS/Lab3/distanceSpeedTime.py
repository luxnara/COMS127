#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the distance traveled over a certain speed over a given period of time with using functions


def distanceSpeedTime(speed, time):
    #CITATION - URL: https://www.calculatorsoup.com/calculators/math/speed-distance-time-calculator.php
    #CITATION - Author: calculatorsoup
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026

    distance = speed * time 
    return distance

def main():
    speed = float(input("What is the speed (speed in meters per second): "))
    time = float(input("What is the time?: "))
    distance = distanceSpeedTime(speed, time)
    print(f" The distance traveled is: {distance}")

if __name__ == "__main__":
    main()