import numpy as np

def l2_normalize(x: np.ndarray, axis: int = -1, eps: float = 1e-12) -> list:
    """
    L2-normalize x along the given axis without using np.linalg.norm.
    """
    # Compute L2 norm manually: sqrt(sum(x^2))
    norm = np.sqrt(np.sum(x ** 2, axis=axis, keepdims=True))
    
    # Clamp values below eps without np.maximum
    safe_norm = np.where(norm < eps, eps, norm)
    
    # Normalize and convert to nested Python list
    return (x / safe_norm).tolist()

