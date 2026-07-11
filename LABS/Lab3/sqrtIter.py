# Yaren Congara                                                                                                   Date: 02/13/2026
# Lab week 3 - This program calculates the square root of a number using the estimation and approximation (Babylonian) method.
# CITATION - URL: https://www.cuemath.com/algebra/square-root-of-2/
# CITATION - Date Accessed: 2-13-2026

def sqrtIter(x, iterations):
    
    y = (x + 1) / 2
    
    for i in range(iterations):
        y = ((x / y) + y) / 2
    
    return y


def main():
    x = float(input("Enter a number to find its square root: "))
    iterations = int(input("Enter number of iterations: "))
    answer = sqrtIter(x, iterations)
    print("The answer is:", answer)


if __name__ == "__main__":
    main()