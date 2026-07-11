# Yaren Congar                                           # 2-21-2026
# Lab: Leap Year Checker
# This program determines if a given year is a leap year using the standard algorithm.

def findLeapYear(year):
    """Return True if year is a leap year, False otherwise."""
    if year % 4 != 0:
        return False
    elif year % 100 != 0:
        return True
    elif year % 400 == 0:
        return True
    else:
        return False

def main():
    year = int(input("Enter a year: "))
    
    answer = findLeapYear(year)
    
    if answer:
        print("YES")
    else:
        print("NO")

if __name__ == "__main__":
    main()