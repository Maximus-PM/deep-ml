import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into n_bins according to indices without loops or add.at."""
    mask = indices[:, None] == np.arange(n_bins)
    return values @ mask
