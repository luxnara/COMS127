#Yaren Congara                                        2-23-2026
#Lab Week 5 
#This code gives you a multiplication table


def multiplicationTable(lowNum, highNum):
    for i in range(lowNum, highNum + 1):
        for j in range(lowNum, highNum + 1):
            result = i * j
            print(str(result).rjust(4), end="")
        print()


def main():
    lowNum = int(input("Please give me a number: "))
    highNum = int(input("Please give me another number: "))
    multiplicationTable(lowNum, highNum)


if __name__ == "__main__":
    main()