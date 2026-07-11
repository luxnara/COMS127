#Yaren Congara                               2-02-2026
#Lab Week 2 - This calculates the annual percentage rate of a loan
#CITATION - URL: https://www.wallstreetprep.com/knowledge/apr-annual-percentage-rate/
#CITATION - Author: wallstreetprep
#CITATION - Date Written/Posted: n.d
#CITATION - Date Accessed: 02-04-2026


interest_charges = float(input("What is the interest charges: "))
fees = float(input("What is the fees: "))
loan_amount = float(input("What is the loan amount: "))
days_in_term = float(input("What is the number of days in the loan term: "))

apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 100

print(f"The APR of the loan is: {apr}")