def calculate_restock(
    predicted_demand: int,
    current_stock: int
) -> int:

    if predicted_demand < 0:
        raise ValueError("Predicted demand cannot be negative")

    if current_stock < 0:
        raise ValueError("Current stock cannot be negative")

    return max(0, predicted_demand - current_stock)