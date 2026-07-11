def annualPercentageRate(interest_charges, fees, loan_amount, days_in_term):
    #CITATION - URL: https://www.wallstreetprep.com/knowledge/apr-annual-percentage-rate/
    #CITATION - Author: wallstreetprep
    #CITATION - Date Written/Posted: n.d
    #CITATION - Date Accessed: 02-04-2026
    apr = (((interest_charges + fees) / loan_amount) / days_in_term) * 365 * 100
    return apr

def compoundAmount(principal, rate, number_compounds, time):
    #CITATION - URL: https://www.calculatorsoup.com/calculators/financial/compound-interest-calculator.php
    #CITATION - Author: calculatorsoup
    #CITATION - Date Written/Posted: n.d.
    #CITATION - Date Accessed: 02-04-2026
    accrued_amount = principal * (1 + (rate / 100) / number_compounds) ** (number_compounds * time)
    compound_interest = accrued_amount - principal
    return compound_interest, accrued_amount

