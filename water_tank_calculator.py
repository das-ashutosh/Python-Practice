length = float(input("Enter tank length (m): "))
width = float(input("Enter tank width (m): "))
height = float(input("Enter tank height (m): "))

if length <= 0 or width <= 0 or height <= 0:
    print("Dimensions must be positive")
else:
    volume = length * width * height
    capacity = volume * 1000

    print("Tank volume:", round(volume, 2), "cubic meters")
    print("Water capacity:", round(capacity, 2), "litres")
