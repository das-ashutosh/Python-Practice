a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))

if a == 0:
    print("Not a quadratic equation")
else:
    d = b**2 - 4*a*c

    print("Discriminant:", d)

    if d > 0:
        print("Two distinct real roots")
    elif d == 0:
        print("Two equal real roots")
    else:
        print("Two complex roots")
