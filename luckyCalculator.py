#Yaren Congara                                                        2-17-2026
#Assignment #2
#This program is a simple calculator that can perform several math operations and generate a lucky number.
#It also prevents divide-by-zero crashes 

import random

print("Lucky Calculator!")
print("By: Yaren Congara")
print("[COM S 127 1]")
print("Please choose what you would like to do?")
choice = input("please enter c for calculator, l for lucky number and q for quit: ")

if choice == "c":

    operation = input("Please Choose a Calculation [+], [-], [*], [/], [//], [%], [**]: ")

    if operation in ["+", "-", "*", "/", "//", "%", "**"]:

        a = int(input("Please Enter An Integer: "))
        b = int(input("Please Enter An Integer: "))

        if operation in ["/", "//", "%"] and b == 0:
            print(f"ERROR in {operation} Function: b = 0 so I am returning the result assuming b=1")
            b = 1  # change zero to one to prevent crash

        if operation == "+":
            result = a + b
        elif operation == "-":
            result = a - b
        elif operation == "*":
            result = a * b
        elif operation == "/":
            result = a / b
        elif operation == "//":
            result = a // b
        elif operation == "%":
            result = a % b
        elif operation == "**":
            result = a ** b

        print("The result of your calculation is:", result)

    else:
        print('ERROR: You must enter one of these operations: "+", "-", "*", "/", "//", "%", or "**"')

elif choice == "l":

    lower_bound = int(input("Please Enter An Integer: "))
    upper_bound = int(input("Please Enter An Integer: "))
    if upper_bound > lower_bound:
        lucky = random.randint(lower_bound, upper_bound)
    else:
        lucky = random.randint(upper_bound, lower_bound)
    print("Your lucky number is:", lucky)

elif choice == "q":
    print("Goodbye!")

else:
    print("ERROR: I did not understand your input... Please try again...")

