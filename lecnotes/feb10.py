
#Mathew Holman                                     2-10-2026

#Selection/ 'If' statements/ 'for' loop demo

#Selection aka if/elif/else allows us to finally do more complicated and interesting code
#Basically, 'if' looks for truth in an expression. If the expression 



#Finally, we have the 

#Ex: 1
#Make function that determines if an integer, x, is positive, negative or zero.
#Return the string "positive", "negative", or "zero" in the appropriate case.

#def numberSign(x):
    #if x > 0:
        #return "positive"
   # elif x < 0:
    #    return "negative"
   # else:
    #    return "zero"
    
#def main():
   # x = int(input("Give me that number:"))
   # answer = numberSign(x)
   # print(f"This number {x} is {answer}")


#Ex: 2
#Given an integer 'n' print "even" if it is even, otherwise print "odd".
#For example, if n=13, print "odd"


def evenOdd(n):
    if n % 2 == 1:
        print("odd")
    else:
        print("even")
    


def main():
    x = int(input("Give me that number:"))
    answer = evenOdd(x)
    print(f"This number {x} is {answer}")
    
     




#def main():
    #if 3 < 2:
        #print("Three is greater than two!")
    #elif 3==2:
        #print("Three is equal to two!")
    #else:
        #print("Three is greater then two!")

    #print("The end!")
 

if __name__ == "__main__":
    main()
