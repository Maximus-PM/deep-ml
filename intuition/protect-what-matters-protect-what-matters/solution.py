def forgetting_cost(old_weights, new_weights, importance):
    total_cost = 0.0
    for old_w, new_w, imp in zip(old_weights, new_weights, importance):
        total_cost += imp * (new_w - old_w) ** 2
    return total_cost
