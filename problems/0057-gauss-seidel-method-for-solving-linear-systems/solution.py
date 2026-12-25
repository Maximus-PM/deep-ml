import numpy as np

def gauss_seidel(A, b, n, x_ini=None):
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    
    # Initialize x with zeros if no initial guess is provided
    x = np.zeros_like(b, dtype=float) if x_ini is None else np.array(x_ini, dtype=float, copy=True)
    
    rows = A.shape[0]
    for _ in range(n):
        for i in range(rows):
            # Dot product uses already-updated entries x[:i] and previous entries x[i+1:]
            s1 = np.dot(A[i, :i], x[:i])
            s2 = np.dot(A[i, i + 1:], x[i + 1:])
            x[i] = (b[i] - s1 - s2) / A[i, i]
            
    return x
