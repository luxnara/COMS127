#Yaren Congara
#4-18-2026
#Lab 9
#this is the updated version of findminmax which handles the value error 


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
        try:
            outputList.append(int(item))
        except ValueError:
            print(f"Error: '{item}' is not a valid integer and will be skipped.")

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

    if len(integerList) == 0:
        print("No valid integers were entered.")
        return

    minAnswer = findMin(integerList)
    maxAnswer = findMax(integerList)

    print("The min is:", minAnswer)
    print("The max is:", maxAnswer)


if __name__ == "__main__":
    main()