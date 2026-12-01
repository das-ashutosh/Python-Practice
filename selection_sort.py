numbers = list(map(int, input("Enter numbers: ").split()))

n = len(numbers)

for i in range(n):
    minimum = i

    for j in range(i + 1, n):
        if numbers[j] < numbers[minimum]:
            minimum = j

    numbers[i], numbers[minimum] = numbers[minimum], numbers[i]

print("Sorted list:", numbers)
