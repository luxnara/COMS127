
#Yaren Congara                               2-9-2026
#Lab Week 3 - this takes input from the users to generate random b=numbers and then returns them after multiplying them with using functions


import random

def randomProduct(a,b,c):
    product = 1 

    for i in range(a):
        random_num = random.randrange(b, c+1)
        product = product * random_num
    return product

def main():
    a = int(input("Enter the number of random values to generate (a): "))
    b = int(input("Enter the lower bound (b): "))
    c = int(input("Enter the upper bound (c): "))

    answer = randomProduct(a,b,c)
    print(f"the answer is: {answer}")

if __name__ == "__main__":
    main()


    