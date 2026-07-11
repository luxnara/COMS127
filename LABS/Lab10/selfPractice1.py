# Text File Word Counter
# Name: Yaren Congara
# Date: April 24, 2026
# Description: This program reads a text file, analyzes the words, and writes the results to an output file.
#Start Time: 8.00
#Stop Time:9.00

def cleanWord(word):
   
    word = word.lower()

    punctuation = ".,!?;:\"'()[]{}<>-/\\"

    word = word.strip(punctuation)

    return word


def readFile(filename):
    
    with open(filename, "r") as inputFile:
        text = inputFile.read()

    return text


def createWordList(text):
    
    rawWords = text.split()
    cleanWords = []

    for word in rawWords:
        cleaned = cleanWord(word)

        if cleaned != "" and cleaned.isalpha():
            cleanWords.append(cleaned)

    return cleanWords


def countWords(wordList):
    
    wordCounts = {}

    for word in wordList:
        if word in wordCounts:
            wordCounts[word] = wordCounts[word] + 1
        else:
            wordCounts[word] = 1

    return wordCounts


def findLongestWord(wordList):
    
    longest = wordList[0]

    for word in wordList:
        if len(word) > len(longest):
            longest = word

    return longest


def findMostCommonWord(wordCounts):
   
    mostCommon = ""

    for word in wordCounts:
        if mostCommon == "":
            mostCommon = word
        elif wordCounts[word] > wordCounts[mostCommon]:
            mostCommon = word

    return mostCommon


def calculateAverageWordLength(wordList):
    
    totalLetters = 0

    for word in wordList:
        totalLetters = totalLetters + len(word)

    average = totalLetters / len(wordList)

    return average


def writeAnalysis(outputFilename, wordList, wordCounts):
    
    totalWords = len(wordList)
    uniqueWords = len(wordCounts)
    longestWord = findLongestWord(wordList)
    mostCommonWord = findMostCommonWord(wordCounts)
    averageLength = calculateAverageWordLength(wordList)

    with open(outputFilename, "w") as outputFile:
        outputFile.write("Text File Word Analysis\n")
        outputFile.write("-----------------------\n")
        outputFile.write("Total words: " + str(totalWords) + "\n")
        outputFile.write("Unique words: " + str(uniqueWords) + "\n")
        outputFile.write("Longest word: " + longestWord + "\n")
        outputFile.write("Most common word: " + mostCommonWord + "\n")
        outputFile.write("Most common word count: " + str(wordCounts[mostCommonWord]) + "\n")
        outputFile.write("Average word length: " + str(round(averageLength, 2)) + "\n")


def main():
    filename = input("Enter the name of the text file: ")

    try:
        text = readFile(filename)
        wordList = createWordList(text)

        if len(wordList) == 0:
            print("No words were found in the file.")
            return

        wordCounts = countWords(wordList)

        outputFilename = "word_analysis.txt"
        writeAnalysis(outputFilename, wordList, wordCounts)

        print("Analysis complete.")
        print("Results were written to", outputFilename)

    except FileNotFoundError:
        print("The file was not found. Please check the file name and try again.")


if __name__ == "__main__":
    main()