principal = float(input("Enter loan amount: "))
rate = float(input("Enter annual interest rate (%): "))
years = int(input("Enter loan duration in years: "))

if principal <= 0 or rate < 0 or years <= 0:
    print("Invalid input")
else:
    months = years * 12
    monthly_rate = rate / (12 * 100)

    if monthly_rate == 0:
        emi = principal / months
    else:
        emi = (
            principal * monthly_rate *
            (1 + monthly_rate) ** months
        ) / ((1 + monthly_rate) ** months - 1)

    print("Monthly EMI: Rs.", round(emi, 2))
    print("Total Payment: Rs.", round(emi * months, 2))
