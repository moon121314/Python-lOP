models = [
    "fraud",
    "sales",
    "fraud",
    "spam",
    "sales",
    "fraud"
]

def count_frequency(models):
    seen = {}

    for model in models:
        seen[model] = seen.get(model, 0) + 1

    return seen


print(count_frequency(models))

