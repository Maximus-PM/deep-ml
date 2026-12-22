import numpy as np

def compute_null_space(A: np.ndarray, tol: float = 1e-10) -> np.ndarray:
    """
    Compute an orthonormal basis for the null space (kernel) of matrix A.
    
    Args:
        A: Input matrix of shape (m, n)
        tol: Tolerance for considering singular values as zero
    
    Returns:
        Matrix of shape (n, k) where k is the dimension of the null space.
        Columns form an orthonormal basis for the null space.
    """
    A = np.asarray(A, dtype=float)
    m, n = A.shape
    
    # full_matrices=True ensures Vt has shape (n, n) even when m < n
    _, s, Vt = np.linalg.svd(A, full_matrices=True)
    
    # Rank is the number of singular values strictly greater than tol
    rank = int(np.sum(s > tol))
    
    # Rows of Vt from index `rank` to `n` span the null space;
    # transposing places them as columns of shape (n, n - rank)
    null_space = Vt[rank:].T
    
    return null_space
