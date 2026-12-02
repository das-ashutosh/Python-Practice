import ipaddress

address = input("Enter an IP address: ")

try:
    ip = ipaddress.ip_address(address)

    print("IP Address:", ip)
    print("Version:", ip.version)
    print("Is Private:", ip.is_private)
    print("Is Global:", ip.is_global)
    print("Is Loopback:", ip.is_loopback)

except ValueError:
    print("Invalid IP address")
