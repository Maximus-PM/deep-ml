import numpy as np

def cholesky_decomposition(A):
    A = np.array(A, dtype=float)
    
    # Check if square and symmetric
    if A.ndim != 2 or A.shape[0] != A.shape[1] or not np.allclose(A, A.T):
        return -1

    n = A.shape[0]
    L = np.zeros((n, n), dtype=float)

    for i in range(n):
        # 1. Compute off-diagonal elements L[i, j] first
        for j in range(i):
            L[i, j] = (A[i, j] - L[i, :j] @ L[j, :j]) / L[j, j]
        
        # 2. Compute diagonal element L[i, i]
        diag_val = A[i, i] - L[i, :i] @ L[i, :i]
        if diag_val <= 0:  # Not positive-definite
            return -1
        L[i, i] = diag_val ** 0.5

    return L.tolist()
