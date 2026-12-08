def expected_empty(customers, popularity):
    return sum((1 - p) ** customers for p in popularity)

