import numpy as np


def softmax_derivative(x: list[float]) -> list[list[float]]:
    """
    Compute the Jacobian matrix of the softmax function.

    Args:
        x: Input vector of real numbers

    Returns:
        Jacobian matrix J where J[i][j] = d(softmax_i)/d(x_j)
    """
    X = np.array(x, dtype=float)
    if X.size == 0:
        return []

    # Shift by max for numerical stability
    shifted = X - np.max(X)
    exp_X = np.exp(shifted)
    s = exp_X / np.sum(exp_X)

    # J[i, j] = s[i] * (delta_{ij} - s[j])
    J = np.diag(s) - np.outer(s, s)

    return J.tolist()
