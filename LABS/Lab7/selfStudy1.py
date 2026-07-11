#Yaren Congara                                          March 25 2026
#Lab7 Self Study Hour 1 
# This program checks if numbers are even or odd and counts how many of each were entered.
#Start Time 12.00 pm
#End Time 13.00 pm
def checkEvenOdd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


def main():
    evenCount = 0
    oddCount = 0

    userInput = input("Enter a number (q to quit): ")

    while userInput != "q":
        num = int(userInput)

        result = checkEvenOdd(num)
        print(result)

        if result == "Even":
            evenCount += 1
        else:
            oddCount += 1

        userInput = input("Enter a number (q to quit): ")

    print("Total even numbers:", evenCount)
    print("Total odd numbers:", oddCount)


if __name__ == "__main__":
    main()

