import numpy as np

def vstack(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Stack 1-D arrays a and b as rows of a (2, n) matrix."""
    e1 = np.array([[1], [0]])  # shape (2, 1)
    e2 = np.array([[0], [1]])  # shape (2, 1)
    return e1 @ a[None, :] + e2 @ b[None, :]