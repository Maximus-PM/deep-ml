import numpy as np

def vector_sum(a: np.ndarray):
    """Sum elements of 1-D array a without np.sum / loops."""
    # Your code here
    I = (np.arange(len(a)) >= 0).astype(int)
    return a@I.T
    pass
