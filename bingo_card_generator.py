import random

columns = [
    random.sample(range(1, 16), 5),
    random.sample(range(16, 31), 5),
    random.sample(range(31, 46), 5),
    random.sample(range(46, 61), 5),
    random.sample(range(61, 76), 5)
]

print(" BINGO CARD")
print(" B   I   N   G   O")

for row in range(5):
    values = [columns[col][row] for col in range(5)]

    if row == 2:
        values[2] = "FREE"

    print(" ".join(f"{str(value):>4}" for value in values))
