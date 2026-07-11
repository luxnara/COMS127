#Mathew Holman.                                                                               2-12-26

#Basics demo for class!
# Boolean Operators
#AND, OR, and NOT
#Order of operations: NOT, AND, OR
#AND rule: False and anything is false (only True if both are True)
#OR rule: True or anything is true (only False if both are False)
#A = True
#B = False
# not A and not B = ?

# Order of operations
# Mathematical operations (PEMDAS)
# Comparison operators: <, >, <=, >=, ==
# Boolean operators (NOT, AND, OR)

#Example:
# x = 3 + 5 > 2 / 4 AND 4 ** 2 + 3 == 5 
# x = False

#For Loops:
#Require several aspects to make it work:
#The first is the 'for' keyword.
#The second is a loop variable.
#The third is a 'collection of stuff'
#The fourth is a colon at the end.
#For loops require something inside to work
#Ex: 
# for i in ["Alice", "Bob", "Charlie", "Daniel"]:
#...

#Items we can use in our 'collection of stuff' include:
#Lists, Strings, Dictionaries, really any iterable type
#The range () function is probably the most commonly used 'collection of stuff' 
#The range() funtion takes three arguments:
# Start - where the 'range' starts 
# Stop - where the 'range' stops (non-inclusive)
# Step - how many items in the range to step by 
# Ex: for i in range (1,10): #[1,2,3,4,5,6,7,8,9]
#range(start, stop,step)

#Example;
#Write a function, that takes an integer, n, as a parameter.
#The function should sum all the numbers from 1 to n, but only if they are divisible by 3.
#Return the final summed value.

def sum(x):
    sum=0
    for i in range (1 , x+1):
        if i % 3 == 0:
            sum += i
    return sum

def main():
    x = int(input("Give me a number: "))
    ans = sum(x)
    print(ans)
    
 
if __name__ == "__main__":
    main()








#for loop example #1
#for name in ["Alice", "Bob", "Charlie", "Daniel"]:
    # print(f"Hello, {name}, it's a nice day today!")
#print(".....................")

#for loop example #2
#for i in range (1, 11): # count from 1 to 10
    #print(i)
#print(".....................")

#for loop example #3
#for i in range (10, 0, -1): #count from 10 to 1
    #print(i)
#print(".....................")

# for loop example #4
#for i in range (2, 16, 2): #count from 2 to 25 by 2s [2,4,6,8,10,12,14]
    #print(i)


#if __name__ == "__main__":
   # main()



 