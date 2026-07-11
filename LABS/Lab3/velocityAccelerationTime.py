#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the final velocity when you have initial velocity and time of acceleration with using functions

def velocityAcceleration(initial_velocity, acceleration, time):
    #CITATION - URL: https://www.calculatorsoup.com/calculators/physics/velocity_a_t.php
    #CITATION - Author: calculatorsoup
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    final_velocity = initial_velocity + (acceleration * time)
    return final_velocity

def main():
    initial_velocity = float(input("What is initial velocity (in meters per second): "))
    acceleration = float(input("What is the acceleration (meters per second squared): "))
    time = float(input("WHat is the time (in seconds): "))
    final_velocity = velocityAcceleration(initial_velocity, acceleration, time)
    print(f"The final velocity is: {final_velocity} ")

if __name__ == "__main__":
    main()