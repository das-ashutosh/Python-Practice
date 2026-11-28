income = float(input("Enter annual taxable income: "))

if income < 0:
    print("Invalid income")

elif income <= 300000:
    tax = 0

elif income <= 600000:
    tax = (income - 300000) * 0.05

elif income <= 900000:
    tax = 15000 + (income - 600000) * 0.10

else:
    tax = 45000 + (income - 900000) * 0.15

if income >= 0:
    print("Annual Income:", income)
    print("Estimated Tax:", round(tax, 2))
    print("Income After Tax:", round(income - tax, 2))
