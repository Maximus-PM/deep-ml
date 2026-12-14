import numpy as np

def qr_decomposition(A: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    """
    Perform QR decomposition using Gram-Schmidt process.
    
    Args:
        A: An m x n matrix represented as list of lists
    
    Returns:
        Tuple of (Q, R) where Q is orthogonal and R is upper triangular
    """
    a = np.asarray(A, dtype=float)
    m, n = a.shape
    
    Q = np.zeros((m, n))
    R = np.zeros((n, n))
    
    for j in range(n):
        s = np.zeros(m)
        for i in range(j):
            R[i, j] = Q[:, i] @ a[:, j]
            s += R[i, j] * Q[:, i]
            
        v = a[:, j] - s
        R[j, j] = np.linalg.norm(v)
        
        if R[j, j] > 1e-12:
            Q[:, j] = v / R[j, j]
            
    return Q.tolist(), R.tolist()
