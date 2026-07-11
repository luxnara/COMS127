#Yaren Congara                                        2-27-2026
#Lab Week 5 
#This code gives you a number diamond

def numberDiamond(num):
    for i in range(1, num + 1):
        for space in range(num - i):
            print(" ", end="")
        
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
    
   
    for i in range(num - 1, 0, -1):

        for space in range(num - i):
            print(" ", end="")
        
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def main():
    num = int(input("Enter a number: "))
    numberDiamond(num)

if __name__ == "__main__":
    main()