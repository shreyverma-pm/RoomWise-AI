def check_budget(selected_items, budget):
    """
    Tool: Budget Calculator

    Calculates total spend and remaining budget.
    """

    total = 0

    for item in selected_items:
        total += item["price"]

    remaining = budget - total

    return {
        "total_spent": total,
        "budget": budget,
        "remaining_budget": remaining,
        "within_budget": remaining >= 0
    }