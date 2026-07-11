#Yaren Congara                                                    2-27-26
#Lab 5
#This code gives you a right triangle


def starRightTriangle(num):
    for i in range(1, num + 1):        
        for j in range(i):             
            print("*", end="")
        print()                        

def main():
    num = int(input("Enter a number: "))
    starRightTriangle(num)

if __name__ == "__main__":
    main()