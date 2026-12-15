import timeit

sales = list(range(1_000_000))


def implementation_a():
    return sum(sales)


def implementation_b():
    total = 0

    for sale in sales:
        total += sale

    return total


time_a = timeit.timeit(implementation_a, number=10)
time_b = timeit.timeit(implementation_b, number=10)

print("Implementation A:", time_a)
print("Implementation B:", time_b)
print("Speed ratio:", time_b / time_a)