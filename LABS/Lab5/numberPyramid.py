#Yaren Congara                                                    2-27-26
#Lab 5
#This code gives you a number pyramid


def numberPyramid(num):
    for i in range(1, num + 1):        
        for space in range(num - i):
            print(" ", end="")
        
        for j in range(1, i + 1):
            print(j, end=" ")
        
        print() 
def main():
    num = int(input("Enter a number: "))
    numberPyramid(num)

if __name__ == "__main__":
    main()
