days = int(input("Enter number of late days: "))

if days < 0:
    print("Invalid number of days")
else:
    if days <= 5:
        fine = days * 2
    elif days <= 10:
        fine = 5 * 2 + (days - 5) * 5
    else:
        fine = 5 * 2 + 5 * 5 + (days - 10) * 10

    print("Late days:", days)
    print("Total fine: Rs.", fine)
