from collections import Counter

n = int(input())
shoes = list(map(int, input().split()))

shoe_count = Counter(shoes)

customers = int(input())

total = 0

for i in range(customers):
    size, price = map(int, input().split())

    if shoe_count[size] > 0:
        total += price
        shoe_count[size] -= 1

print(total)
