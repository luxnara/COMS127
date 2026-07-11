#Yaren Congara
#05-01-2026
#Lab 9
#Start Time: 9:00 PM
#End Time: 10:00 PM
#This code allows the user to play a guessing game



import random


def checkGuess(guess, answer):
    if guess < answer:
        return "Too low"
    elif guess > answer:
        return "Too high"
    else:
        return "Correct"


def main():
    answer = random.randint(1, 20)
    guess = int(input("Guess a number from 1 to 20: "))

    while checkGuess(guess, answer) != "Correct":
        print(checkGuess(guess, answer))
        guess = int(input("Guess again: "))

    print("Correct!")


if __name__ == "__main__":
    main()