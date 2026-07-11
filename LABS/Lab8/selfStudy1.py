# Yaren Congara
# 2026-04-02
# Lab 8
# Description: This program takes multiple quiz scores, calculates the average,
# and prints the corresponding letter grade.
# Start time: 8:00 PM
# End time: 9:00 PM

def main():
    total = 0

    for i in range(5):
        score = float(input("Enter quiz score(out of a hunreds): "))
        total = total + score

    average = total / 5
    print("Average:", average)

    if average >= 90:
        print("Letter grade: A")
    elif average >= 80:
        print("Letter grade: B")
    elif average >= 70:
        print("Letter grade: C")
    elif average >= 60:
        print("Letter grade: D")
    else:
        print("Letter grade: F")


if __name__ == "__main__":
    main()