# Mathew Holman                                                                                                                 2-3-2026
#Functions demo for class!

#What is a function?
#Math 
#Return a value
#Take input
# f(x) = x ** 2

#functions can have parameters and arguments 
#what is the difference?
# parameters exists when defining a function
# arguments are used when calling a function

#ex: Make a function that adds two numbers


#ef add_two(a,b): #Here, our parameters are 'a' and 'b'
##return a + b. # In order to return a value, we must explicitly say so
#sum = add_two(3,5)
#print("The answer is:", sum)
#print("The answer is:"+ str(sum))
#print(f"The answer is: {sum}")

#def minToSec(minutes):
    #return minutes * 60

#minutes = int(input("Please enter the number of minutes: "))
#seconds = minToSec(minutes)
#print(seconds)
    

#Typically, you use a function for a single calculation 
#Generally, you do not take inout inside a function used for a calculation
#The reason for this, is because you don't really know the context in which 
#someone might want to use the function. 
#For example - you could be getting input from s text file, or the internet, etc.

def areaOfRectangle(h,w):
    return h * w
#h = int(input("What is the height of the rectangle: "))
#w = int(input("What is the width of the rectangle: "))
#area = areaOfRectangle(h,w)
#print("The area is:", area)

def areaOfSquare(s):
    return areaOfRectangle(s,s)
sidelenght = int(input("What is the sidelenght of the square: "))
print("The area of the square is: ",areaOfRectangle(s,s) )




