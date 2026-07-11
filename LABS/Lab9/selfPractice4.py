#Yaren Congara
#05-01-2026
#Lab 9
#Start Time: 10:00 PM
#End Time: 11:00 PM
#This code allows the user to play a hangman kind of game



def makeDisplay(secret, guessedLetters):
    display = ""

    for ch in secret:
        if ch in guessedLetters:
            display += ch + " "
        else:
            display += "_ "

    return display


def isWordGuessed(secret, guessedLetters):
    for ch in secret:
        if ch not in guessedLetters:
            return False

    return True


def addGuess(guessedLetters, guess):
    if guess not in guessedLetters:
        guessedLetters.append(guess)
        return True

    return False


def main():
    secret = "python"
    guessedLetters = []
    tries = 8

    while tries > 0 and not isWordGuessed(secret, guessedLetters):
        print("\nWord:", makeDisplay(secret, guessedLetters))
        print("Guessed letters:", guessedLetters)
        print("Tries left:", tries)

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter one letter only.")
        elif not addGuess(guessedLetters, guess):
            print("You already guessed that letter.")
        elif guess not in secret:
            print("Wrong guess.")
            tries -= 1
        else:
            print("Good guess.")

    if isWordGuessed(secret, guessedLetters):
        print("You guessed the word:", secret)
    else:
        print("You lost. The word was:", secret)


if __name__ == "__main__":
    main()