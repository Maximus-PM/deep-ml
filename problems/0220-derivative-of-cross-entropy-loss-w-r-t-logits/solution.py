import math


def cross_entropy_derivative(logits: list[float], target: int) -> list[float]:
    """
    Compute the derivative of cross-entropy loss with respect to logits.

    Args:
        logits: Raw model outputs (before softmax)
        target: Index of the true class (0-indexed)

    Returns:
        Gradient vector where gradient[i] = dL/d(logits[i])
    """
    max_logit = max(logits)
    exp_shifted = [math.exp(x - max_logit) for x in logits]
    total = sum(exp_shifted)
    probs = [x / total for x in exp_shifted]

    return [probs[i] - 1.0 if i == target else probs[i] for i in range(len(logits))]
