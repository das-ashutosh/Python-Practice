import random

cards = ["A", "A", "B", "B", "C", "C"]
random.shuffle(cards)

matched = set()
attempts = 0

while len(matched) < 6:
    print("\nCards:", [
        cards[i] if i in matched else "*"
        for i in range(6)
    ])

    try:
        first = int(input("Choose first position (1-6): ")) - 1
        second = int(input("Choose second position (1-6): ")) - 1
    except ValueError:
        print("Enter valid numbers")
        continue

    if (first not in range(6) or second not in range(6)
            or first == second
            or first in matched or second in matched):
        print("Invalid selection")
        continue

    attempts += 1

    print("Selected:", cards[first], cards[second])

    if cards[first] == cards[second]:
        print("Match found!")
        matched.update([first, second])
    else:
        print("No match!")

print("\nCongratulations! All pairs matched.")
print("Total attempts:", attempts)
