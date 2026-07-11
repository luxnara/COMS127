#Yaren Congara                                           15-03-2026
#Lab 6 
# This code tells you if the word you entered is a palindrome word or not

import reverseString


def palindromeCheckV1(word):
    variable = reverseString.reverseStringV2(word)
    if variable == word:
        return True
    else:
        return False


def main():
    word = input("Can you please enter your word? ")
    result = palindromeCheckV1(word)
    print(result)


if __name__ == "__main__":
    main()


def main():
    word = str(input("Can you please enter your word? "))
    result= palindromeCheckV2(word)
    print(result)

def palindromeCheckV2(word):
    left = 0
    right= len(word) - 1
    
    while left < right:
        if word[left] != word[right]:
            return False 
        left += 1
        right -= 1
    return True

if __name__ == "__main__":
    main()
   

