principal = float(input("Enter principal amount: "))
rate = float(input("Enter annual interest rate (%): "))
time = float(input("Enter time in years: "))
frequency = int(input("Compounds per year: "))

if principal < 0 or rate < 0 or time < 0 or frequency <= 0:
    print("Invalid input")
else:
    amount = principal * (
        1 + rate / (100 * frequency)
    ) ** (frequency * time)

    interest = amount - principal

    print("Final Amount:", round(amount, 2))
    print("Compound Interest:", round(interest, 2))
