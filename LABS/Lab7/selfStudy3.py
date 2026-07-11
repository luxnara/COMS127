# Name: Yaren Congara
# Date: March 26, 2026
# Lab #7 Self Study Hour 3
# Description: This program asks the user for words until quit is entered, then prints the word length and reverse.
# Start Time: 10:00 PM
# End Time: 11:00 PM

def reverseWord(word):
    reversedWord = ""

    for letter in word:
        reversedWord = letter + reversedWord

    return reversedWord


def main():
    userWord = input("Enter a word (type quit to stop): ")
    wordCount = 0

    while userWord != "quit":
        print("Length:", len(userWord))
        print("Reversed:", reverseWord(userWord))

        wordCount += 1
        userWord = input("Enter a word (type quit to stop): ")

    print("Total words entered:", wordCount)


if __name__ == "__main__":
    main()