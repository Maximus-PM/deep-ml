import numpy as np

def check_positive_definite(matrix: list) -> dict:
    """
    Check if a matrix is positive definite and compute its eigenvalues.
    
    Args:
        matrix: A 2D list representing a square matrix
        
    Returns:
        dict with 'is_positive_definite' (bool) and 'eigenvalues' (list of floats sorted ascending)
    """
    arr = np.asarray(matrix, dtype=float)
    
    # 1. Must be a 2D square matrix and symmetric
    if arr.ndim != 2 or arr.shape[0] != arr.shape[1] or not np.allclose(arr, arr.T):
        evals = np.linalg.eigvals(arr)
        sorted_evals = sorted(np.round(evals.real, 4).tolist())
        return {
            'is_positive_definite': False,
            'eigenvalues': sorted_evals
        }
    
    # 2. eigvalsh returns real eigenvalues already sorted in ascending order
    evals = np.linalg.eigvalsh(arr)
    
    # 3. Check positivity before rounding (using a small tolerance for floating-point safety)
    is_pd = bool(np.all(evals > 1e-10))
    
    return {
        'is_positive_definite': is_pd,
        'eigenvalues': np.round(evals, 4).tolist()
    }

    pass