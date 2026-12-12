import numpy as np

def compute_chain_rule_gradient(functions: list[str], x: float) -> float:
    """
    Compute derivative of composite functions using chain rule.
    Args:
        functions: List of function names (applied right to left)
                   Available: 'square', 'sin', 'exp', 'log'
        x: Point at which to evaluate derivative
    Returns:
        Derivative value at x
    """
    val = float(x)
    grad = 1.0  # Base derivative: d/dx (x) = 1

    # Traverse right-to-left (from innermost function to outermost)
    for func in reversed(functions):
        if func == "square":
            grad *= 2 * val
            val = val ** 2
        elif func == "sin":
            grad *= np.cos(val)
            val = np.sin(val)
        elif func == "exp":
            exp_val = np.exp(val)
            grad *= exp_val
            val = exp_val
        elif func == "log":
            grad *= 1.0 / val
            val = np.log(val)
        else:
            raise ValueError(f"Unsupported function: {func}")

    return float(grad)
