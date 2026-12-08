def skill(made, shots, guess_weight):
    # Add pseudo-makes (0.5 * guess_weight) and pseudo-shots (guess_weight)
    return (made + 0.5 * guess_weight) / (shots + guess_weight)
