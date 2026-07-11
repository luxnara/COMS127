#Yaren Congara
#04-30-2026
#Lab 9
#Start Time: 8:00 PM
#End Time: 9:00 PM
#This code allows the user to find the average




def getInputs():
    values = []
    userInput = input("Enter a number (* to stop): ")

    while userInput != "*":
        values.append(userInput)
        userInput = input("Enter a number (* to stop): ")

    return values


def convertToFloats(lst):
    numbers = []

    for item in lst:
        try:
            numbers.append(float(item))
        except ValueError:
            print(f"Error: '{item}' is not a valid number and will be skipped.")

    return numbers


def findAverage(numbers):
    total = 0

    for num in numbers:
        total += num

    return total / len(numbers)


def main():
    stringValues = getInputs()
    numberValues = convertToFloats(stringValues)

    if len(numberValues) == 0:
        print("No valid numbers were entered.")
    else:
        average = findAverage(numberValues)
        print("Average:", average)


if __name__ == "__main__":
    main()