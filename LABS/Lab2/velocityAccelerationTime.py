#Yaren Congara                               2-02-2026
#Lab Week 2 - This calculates the final velocity when you have initial velocity and time of acceleration
#CITATION - URL: https://www.calculatorsoup.com/calculators/physics/velocity_a_t.php
#CITATION - Author: calculatorsoup
#CITATION - Date Written/Posted: n.d.
#CITATION - Date Accessed: 02-04-2026

initial_velocity = float(input("What is initial velocity (in meters per second): "))
acceleration = float(input("What is the acceleration (meters per second squared): "))
time = float(input("WHat is the time (in seconds): "))


final_velocity = initial_velocity + (acceleration * time)

print(f"The final velocity is: {final_velocity} ")