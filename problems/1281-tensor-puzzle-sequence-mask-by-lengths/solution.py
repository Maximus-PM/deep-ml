import numpy as np


def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    out = values.copy()
    for i in range(len(values)):
        out[i, lengths[i] :] = 0
    return out

