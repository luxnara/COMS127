#Yaren Congara                               2-02-2026
#Lab Week 2 - This calculates the compund amount
#CITATION - URL: https://www.calculatorsoup.com/calculators/financial/compound-interest-calculator.php
#CITATION - Author: calculatorsoup
#CITATION - Date Written/Posted: n.d.
#CITATION - Date Accessed: 02-04-2026

principal = float(input("What is the principal amount?: "))
rate = float(input("What is the annual interest rate (as %): "))
number_compounds = float(input("What is the number of times interest compounds per year?: "))
time = float(input("What is the time in years?: "))

accrued_amount = principal * (1 + (rate / 100) / number_compounds) ** (number_compounds * time)
compound_interest = accrued_amount - principal

print(f"The total accrued amount after {time} years is: {accrued_amount}")
print(f"The compound interest earned is: {compound_interest}")