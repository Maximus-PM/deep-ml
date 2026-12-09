import numpy as np


def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    c = v[g]
    zeros = np.zeros(len(v) - len(c), dtype=v.dtype)
    return np.concatenate((c, zeros))
