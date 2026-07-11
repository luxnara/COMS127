# Name: Yaren Congara
# Date: March 26, 2026
# Lab #7 Self Study Hour 2
# Description:  This program prints the multiplication table of a number and finds the sum of the products.
# Start Time: 9.00pm
# End Time: 10.00 pm 

def printTable(number):
    total = 0

    for i in range(1, 11):
        answer = number * i
        print(number, "x", i, "=", answer)
        total += answer

    return total


def main():
    number = int(input("Enter a number: "))
    total = printTable(number)
    print("The sum of the products is:", total)


if __name__ == "__main__":
    main()