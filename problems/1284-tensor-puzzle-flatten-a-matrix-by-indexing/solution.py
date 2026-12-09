
import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Flatten 2-D array A in row-major order without reshape/ravel/flatten."""
    nrows, ncols = A.shape
    idx = np.arange(nrows * ncols)
    rows = idx // ncols
    cols = idx % ncols
    return A[rows, cols]
