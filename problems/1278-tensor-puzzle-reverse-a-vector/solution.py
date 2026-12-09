import numpy as np

def flip(a: np.ndarray) -> np.ndarray:
    """Reverse 1-D array a without slicing a[::-1]."""
    # Your code here
    return [a[len(a)-1-i] for i in range(len(a))]
    pass
