#Yaren Congara
#03/26/2026
#Lab #7
#This program takes number inputs as strings, converts them to integers, and finds the minimum and maximum values in the list.


def listInput():
    inputList = []
    userInput = input("Enter a string - a number - (* to stop): ")

    while userInput != "*":
        inputList.append(userInput)
        userInput = input("Enter a string (* to stop): ")

    return inputList


def convertList(lst):
    outputList = []

    for item in lst:
        outputList.append(int(item))

    return outputList


def findMin(lst):
    answer = lst[0]

    for item in lst:
        if item < answer:
            answer = item

    return answer


def findMax(lst):
    answer = lst[0]

    for item in lst:
        if item > answer:
            answer = item

    return answer


def main():
    stringList = listInput()

    if len(stringList) == 0:
        print("No numbers were entered.")
        return

    integerList = convertList(stringList)
    minAnswer = findMin(integerList)
    maxAnswer = findMax(integerList)

    print("The min is:", minAnswer)
    print("The max is:", maxAnswer)


if __name__ == "__main__":
    main()