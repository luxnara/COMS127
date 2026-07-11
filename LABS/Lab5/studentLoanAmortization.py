#Yaren Congara                                                          02-27-2026
#Lab 5 
#This code calculates monthly payment of a loan
#CITATION - URL: https://www.investopedia.com/terms/a/amortization.asp
#CITATION - Author: investopedia
#CITATION - Date Written/Posted: n.d.
#CITATION - Date Accessed: 02-27-2026

def studentLoanAmortization(principal, yearlyInterestRate, numberOfYears):

    months = numberOfYears * 12
    monthlyRate = yearlyInterestRate / 12

  
    monthlyPayment = (
        principal * monthlyRate /
        (1 - (1 + monthlyRate) ** (-months))
    )

    balance = principal

    w = 18

    print(f"{'Period':<{w}}"
          f"{'Total Payment':<{w}}"
          f"{'Interest Due':<{w}}"
          f"{'Principal Due':<{w}}"
          f"{'Balance':<{w}}")

    for period in range(1, months + 1):

        interestDue = balance * monthlyRate
        principalDue = monthlyPayment - interestDue
        balance -= principalDue

       
        if balance < 0:
            balance = 0

        print(f"{period:<{w}d}"
              f"{monthlyPayment:<{w}.2f}"
              f"{interestDue:<{w}.2f}"
              f"{principalDue:<{w}.2f}"
              f"{balance:<{w}.2f}")


def main():
    principal = float(input("Enter loan principal: "))
    yearlyInterestRate = float(input("Enter yearly interest rate (decimal): "))
    numberOfYears = int(input("Enter number of years: "))

    studentLoanAmortization(principal, yearlyInterestRate, numberOfYears)


if __name__ == "__main__":
    main()