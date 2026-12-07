message = input("Enter encrypted message: ")
shift = int(input("Enter shift value: "))

decrypted = ""

for char in message:
    if char.isupper():
        decrypted += chr((ord(char) - 65 - shift) % 26 + 65)
    elif char.islower():
        decrypted += chr((ord(char) - 97 - shift) % 26 + 97)
    else:
        decrypted += char

print("Decrypted message:", decrypted)
