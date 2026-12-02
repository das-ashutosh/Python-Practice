inventory = {}

while True:
    print("\n1. Add Product")
    print("2. Update Stock")
    print("3. Display Inventory")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Product name: ")
        quantity = int(input("Quantity: "))
        inventory[name] = inventory.get(name, 0) + quantity
        print("Product added")

    elif choice == "2":
        name = input("Product name: ")
        if name in inventory:
            quantity = int(input("New quantity: "))
            if quantity >= 0:
                inventory[name] = quantity
                print("Stock updated")
            else:
                print("Quantity cannot be negative")
        else:
            print("Product not found")

    elif choice == "3":
        print("\nCurrent Inventory:")
        for name, quantity in inventory.items():
            print(name, ":", quantity)

    elif choice == "4":
        break

    else:
        print("Invalid choice")
