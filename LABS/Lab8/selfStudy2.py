# Yaren Congara
# 2026-04-02
# Lab 8
# Description: This program checks whether a password is valid based on
# length, letters, and numbers.
# Start time: 9:00 PM
# End time: 10:00 PM

def main():
    password = input("Enter a password: ")
    confirmPassword = input("Re-enter your password: ")

    hasLetter = False
    hasDigit = False
    hasSpecial = False
    hasSpace = False

    specialChars = "!@#$%^&*()-_+=<>?/.,:;[]{}"

    for ch in password:
        if ch.isalpha():
            hasLetter = True
        elif ch.isdigit():
            hasDigit = True
        elif ch in specialChars:
            hasSpecial = True
        elif ch == " ":
            hasSpace = True

    if password != confirmPassword:
        print("Invalid password: passwords do not match.")
    elif len(password) < 8:
        print("Invalid password: must be at least 8 characters.")
    elif hasSpace:
        print("Invalid password: cannot contain spaces.")
    elif not hasLetter:
        print("Invalid password: must contain at least one letter.")
    elif not hasDigit:
        print("Invalid password: must contain at least one digit.")
    elif not hasSpecial:
        print("Invalid password: must contain at least one special character.")
    else:
        print("Valid password")


if __name__ == "__main__":
    main()

