#Yaren Congara                               2-13-2026
#Lab Week 3 - This calculates the annual percentage rate of a loan with using a function

def annualPercentageRate(interest_charges, fees, loan_amount, days_in_term):
    #CITATION - URL: https://www.wallstreetprep.com/knowledge/apr-annual-percentage-rate/
    #CITATION - Author: wallstreetprep
    #CITATION - Date Written/Posted: n.d
    #CITATION - Date Accessed: 02-04-2026
    apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 365 * 100
    return apr
    
def main():
    interest_charges = float(input("What is the interest charges: "))
    fees = float(input("What is the fees: "))
    loan_amount = float(input("What is the loan amount: "))
    days_in_term = float(input("What is the number of days in the loan term: "))
    apr = annualPercentageRate(interest_charges, fees, loan_amount,days_in_term)
    print(f"The APR of the loan is: {apr}")

if __name__ == "__main__":
    main()