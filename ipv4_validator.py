def validate_ip(ip):
    parts = ip.split(".")

    if len(parts) != 4:
        return False

    for part in parts:
        if not part.isdigit():
            return False

        if len(part) > 1 and part.startswith("0"):
            return False

        if not 0 <= int(part) <= 255:
            return False

    return True


address = input("Enter IPv4 address: ")

if validate_ip(address):
    print("Valid IPv4 address")
else:
    print("Invalid IPv4 address")
