from collections import Counter

with open("input.txt", "r") as f:
    numbers = [int(v) for v in f.read().split()]

counter = Counter(numbers)
top3 = sorted((count, item) for item, count in counter.items())[:3]
a, b, c = [item for _, item in top3]
print(a, b, c)
print(a * b * c)