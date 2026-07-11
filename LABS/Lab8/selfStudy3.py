# Yaren Congara
# 2026-04-03
# Lab 8
# Description: This program asks for item prices, calculates subtotal,
# tax, and total.
# Start time: 9:30 PM
# End time: 10:30 PM

def main():
    subtotal = 0
    numItems = int(input("How many items do you have? "))

    for i in range(numItems):
        price = float(input("Enter item price: "))
        subtotal = subtotal + price

    tax = subtotal * 0.07
    total = subtotal + tax

    print("Subtotal:", subtotal)
    print("Tax:", tax)
    print("Total:", total)


if __name__ == "__main__":
    main()