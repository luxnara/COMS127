# Name: Yaren Congara
# Date: March 29, 2026
# Lab #7 Self Study Hour 5
# Description: This program takes number inputs, takes their average and then tells how many of them are above average
# Start Time: 8:30 PM
# End Time: 9:30 PM

def main():
    numbers = []

    count = int(input("How many numbers do you want to enter? "))

    for i in range(count):
        value = float(input("Enter a number: "))
        numbers.append(value)

    average = find_average(numbers)
    above = count_above_average(numbers, average)

    print("Numbers:", numbers)
    print("Average:", average)
    print("How many numbers are above average:", above)


def find_average(numbers):
    total = 0

    for num in numbers:
        total += num

    return total / len(numbers)


def count_above_average(numbers, average):
    count = 0

    for num in numbers:
        if num > average:
            count += 1

    return count


if __name__ == "__main__":
    main()