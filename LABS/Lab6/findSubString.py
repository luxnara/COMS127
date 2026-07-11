
#Yaren Congara                                           25-04-2026
#Lab 6 
# This code finds the substring in a string and gives the index of the first character of substring



def findSubStringV1(original_string, substring):
    index = original_string.find(substring)
    return index


def main():
    original_string = input("Can you please enter the original string? ")
    substring = input("Can you please enter the substring? ")

    result = findSubStringV1(original_string, substring)
    print(result)


if __name__ == "__main__":
    main()



def findSubStringV2(original_string, substring):
    if substring in original_string:
        index = original_string.index(substring)
        return index
    else:
        return -1


def main():
    original_string = input("Can you please enter the original string? ")
    substring = input("Can you please enter the substring? ")

    result = findSubStringV2(original_string, substring)
    print(result)


if __name__ == "__main__":
    main()



def findSubStringV3(original_string, substring):
    for i in range(len(original_string) - len(substring) + 1):
        match = True

        for j in range(len(substring)):
            if original_string[i + j] != substring[j]:
                match = False

        if match == True:
            return i

    return -1


def main():
    original_string = input("Can you please enter the original string? ")
    substring = input("Can you please enter the substring? ")

    result = findSubStringV3(original_string, substring)
    print(result)


if __name__ == "__main__":
    main()