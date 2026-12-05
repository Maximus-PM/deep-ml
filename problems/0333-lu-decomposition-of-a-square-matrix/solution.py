import numpy as np

def lu_decomposition(A):
    A = np.array(A, dtype=float)
    n = A.shape[0]
    
    L = np.eye(n)
    U = np.zeros((n, n))

    for i in range(n):
        # Compute the ith row of U
        U[i, i:] = A[i, i:] - L[i, :i] @ U[:i, i:]
        
        if U[i, i] == 0:
            raise ValueError("Zero pivot encountered; decomposition without pivoting failed.")
        
        # Compute the ith column of L
        L[i+1:, i] = (A[i+1:, i] - L[i+1:, :i] @ U[:i, i]) / U[i, i]

    return L, U
