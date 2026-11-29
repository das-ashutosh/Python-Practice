import math

a = float(input("Enter first side: "))
b = float(input("Enter second side: "))

if a <= 0 or b <= 0:
    print("Sides must be positive")
else:
    hypotenuse = math.sqrt(a**2 + b**2)

    print("Hypotenuse:", round(hypotenuse, 2))
