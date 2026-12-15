import numpy as np


def jacobian_matrix(f, x: list[float], h: float = 1e-5) -> list[list[float]]:
    """
    Compute the Jacobian matrix using numerical differentiation.
    
    Args:
        f: Function that takes a list and returns a list
        x: Point at which to evaluate the Jacobian
        h: Step size for finite differences
    
    Returns:
        Jacobian matrix as list of lists
    """
    if h <= 0:
        raise ValueError("Step size h must be positive.")

    x_arr = np.array(x, dtype=float)
    n = len(x_arr)
    if n == 0:
        return []

    # Evaluate once to determine output dimension m
    f0 = np.asarray(f(x_arr.tolist()), dtype=float)
    m = len(f0)

    J = np.zeros((m, n), dtype=float)

    for j in range(n):
        step = np.zeros(n, dtype=float)
        step[j] = h

        f_plus = np.asarray(f((x_arr + step).tolist()), dtype=float)
        f_minus = np.asarray(f((x_arr - step).tolist()), dtype=float)

        J[:, j] = (f_plus - f_minus) / (2.0 * h)

    return J.tolist()
