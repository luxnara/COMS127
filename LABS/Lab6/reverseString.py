#Yaren Congara                                                   2-27-2026
#Lab 6
#This code takes a word from you and returns it reversed

def reverseStringV1(word):
    l = len(word)
    output = word[l+1::-1]
    return output

def main():
    word = str(input("Can you please enter a word: "))
    output = reverseStringV1(word)
    print(output)

if __name__ == "__main__":
    main()



def reverseStringV2(word):
    word2 = "".join(reversed(word))
    return word2



def main():
    word = input("Can you please enter a word: ")
    word2 = reverseStringV2(word)
    print(word2)

if __name__ == "__main__":
    main()



def main():
    word= str(input("Can you please enter the word? "))
    result = reverseStringV3(word)
    print(result)


def reverseStringV3(word):
    k=len(word)
    reversed_word = ""
    for i in range(k):
        a = k-1-i
        b = word[a]
        reversed_word += b
    return reversed_word

if __name__== "__main__":
    main()

        


def main():
    word = str(input("Can you please enter a word?" ))
    result = reverseStringV4(word)
    print(result)

def reverseStringV4(word):
    reversed_word = ""
    for letter in word:
        reversed_word = letter + reversed_word
    return reversed_word

if __name__ == "__main__":
    main()



def main():
    word = str(input("Can you please enter a word?"))
    result = reverStringv5(word)
    print(result)


def reverStringv5(word):
    a = len(word)-1
    reversed_word = ""
    while a >= 0:
        b = word[a]
        reversed_word += b
        a = a - 1
    return reversed_word
        
        
    
if __name__ == "__main__":
    main()