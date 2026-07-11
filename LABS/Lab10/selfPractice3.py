# Name: Yaren Congara
# 4-25-2026
# Lab 10
# Description: Converts temperatures and saves conversion history to a file.
# Start Time: 8:00
# Stop Time: 9:00

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def save_conversion(text):
    output_file = open("temperature_log.txt", "a")
    output_file.write(text + "\n")
    output_file.close()


def main():
    choice = ""

    while choice != "3":
        print()
        print("Temperature Converter")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Quit")

        choice = input("Choose an option: ")

        try:
            if choice == "1":
                celsius = float(input("Enter Celsius: "))
                fahrenheit = celsius_to_fahrenheit(celsius)
                result = str(celsius) + " C = " + str(round(fahrenheit, 2)) + " F"
                print(result)
                save_conversion(result)

            elif choice == "2":
                fahrenheit = float(input("Enter Fahrenheit: "))
                celsius = fahrenheit_to_celsius(fahrenheit)
                result = str(fahrenheit) + " F = " + str(round(celsius, 2)) + " C"
                print(result)
                save_conversion(result)

            elif choice == "3":
                print("Goodbye.")

            else:
                print("Invalid option.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()