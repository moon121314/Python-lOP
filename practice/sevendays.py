import random

sales = []

for day in range(7):
    quantity = random.randint(10, 30)
    sales.append(quantity)

print(sales)

import random

random.seed(42)

sales = [
    random.randint(10, 30)
    for _ in range(7)
]

print(sales)