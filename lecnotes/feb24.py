#Lecture 11

#Strings
#What is a string?
#A string is a sequence of characters
#Strings are enclosed in quotation marks - either single quotes or double quotes
#Strings are ordered - the sequence of characters is not random, and does not change
#Strings are immutable
#Immutable types do not change
#In the case of strings, the characters of the string do not. change
#String indexing occurs in square brackets appended to the variable name, with a number inside
#Ex:
#          012345678
#s = DRAGONFRUIT
#Strings can also be indexed into in reverse
#Ex:
#          etc. -3 -2 -1
#s =      DRAGON U  I  T
#Remember - indexing starts at 0 when going 'forward', nd starts at -1 when going backwards
#-------------------------------------------------------

#String Concatenation
#Ex:
#s1 = "Hello"
#s2 = "world"
#s3 = s1 + s2 # s3 = "helloworld"
#one thing to keep in mind is that only strings can be concatenated
#it does not work with strings and numbers (or other data types)
#in order to fix this, we need to make sure tht everything we want to concatenate is a string
#---------------------------------------------------------

#String Repetition
#Repetition means repeating strings (we can multiply strings with an integer)
#Ex:
#s = "T-Rex" * 7 
#----------------------------------------------------------

#String Iteration
#Strings are ordered sequences
#As such, we can loop over them
#This can happen in two ways:
#By index
#By character
#The len() function reutrns the number of items in a collection (such as a string)
#This will allow us to know what the indices are wtih the range() function
#There are two kinds of 'for' loops that allow iteration
#Normal - which uses the 'range()' function and allows us to know the index of a character
# 'for each' loop - which returns individual characters directly
#It's important for us to know which one we want to use 
#If we only the character (but not the index) we use the 'for each' loop
#If we ever need the index we use the normal version with the range() function
#---------------------------------------------------------------

#Parsing Strings
#Parsing means examining characters and extracting information
#For example, we can count the vowels in a string 

#----------------------------------------------------------------

#Building Strings
#We can use what we've learned so far to build up new strings (string concatentation)
#Ex: Write a function that takes a string, s, as a parameter, and returns a new string
#such that all the characters of the old string are delinated with dashes.
#For example, when s = "cat" we return "c-a-t"

def concatenateWithDashes(s):
    newString = ""
    for letter in s:
        newString = newString + letter + "-"
    return newString

#Ex: Write a function that takes a string, s, as a parameter, and returns a new string
#such that all the characters of the old string are delinated with dashes - except for the last one
#For example, when s = "cat" we return "c-a-t"

def correctString(s):
    pass

def main():
    #string built example
    inputString = input("Please enter a string: ")
    outputString = concatenateWithDashes(inputString)
    print(f"The 'dashed' version of {inputString} is: {outputString}")

    #vowel counting demo 
    #bakugan = "I dont know..."
    #count = 0 
    #for letter in bakugan:
        #if letter in "aeiouAEIOU":
            #count += 1
    #print(f"The number of vowels in '(bakugan)' is: {count}")

    #String iteration by index (normal for loop with range())
    #lumberjack = "Rage"
    #for i in range(0, len(lumberjack)):
        #print(i)
        #print(lumberjack[i])

    #string iteration by value(for each loop)
    #giantRealisticFlyingTiger = "It moves byrainbows..."
    #for letter in giantRealisticFlyingTiger:
        #print(letter)

    #String example:
    #name = "Alice"
    #message = 'hello world!'
    #print(message)

    #String immutability test:
    #bouncyCastle = "Take your shoes off before going inside!"
    #print(bouncyCastle)
    #print(bouncyCastle[2])

    # # bouncyCastle[2] = "X"
    # # print(bouncyCastle)
    # # string indexing test
    # s = "DRAGONFRUIT"
    #PRINT(s[-1])

    # # string concatenation test 
    # s1 = "hello"
    # s2 = "world"
    # s3 = s1 + s2
    # print(s3)

    #s4 = 5
    #s5 = s3 + str(s4)
    #print(s5)

    # # string repetition test
    # favoriteDinosaur = "T - Rex" * 7
    #print(favoriteDinasaur)

if __name__ == "__main__":
    main()




    



        


    





