import math

n = int(input("Enter total items (n): "))
r = int(input("Enter selected items (r): "))

if n < 0 or r < 0 or r > n:
    print("Invalid values")
else:
    permutation = math.factorial(n) // math.factorial(n-r)
    combination = permutation // math.factorial(r)

    print("Permutation:", permutation)
    print("Combination:", combination)
