print("Length Unit Converter")
print("1. Kilometers to Miles")
print("2. Miles to Kilometers")
print("3. Meters to Feet")
print("4. Feet to Meters")

choice = input("Enter choice: ")
value = float(input("Enter value: "))

if choice == "1":
    result = value * 0.621371

elif choice == "2":
    result = value * 1.60934

elif choice == "3":
    result = value * 3.28084

elif choice == "4":
    result = value * 0.3048

else:
    print("Invalid choice")
    result = None

if result is not None:
    print("Converted value:", round(result, 3))
