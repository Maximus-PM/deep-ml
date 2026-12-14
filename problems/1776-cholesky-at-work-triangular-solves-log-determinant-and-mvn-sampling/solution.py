import numpy as np

def forward_sub(L, b):
    """Solve Lx = b for lower-triangular matrix L."""
    L = np.asarray(L, dtype=float)
    b = np.asarray(b, dtype=float)
    n = L.shape[0]
    x = np.zeros_like(b, dtype=float)
    
    for i in range(n):
        if L[i, i] == 0:
            raise ValueError("Matrix is singular.")
        # Subtract dot product of already-solved entries from b[i]
        s = L[i, :i] @ x[:i]
        x[i] = (b[i] - s) / L[i, i]
        
    return x


def back_sub(U, y):
    """Solve Ux = y for upper-triangular matrix U."""
    U = np.asarray(U, dtype=float)
    y = np.asarray(y, dtype=float)
    n = U.shape[0]
    x = np.zeros_like(y, dtype=float)
    
    for i in range(n - 1, -1, -1):
        if U[i, i] == 0:
            raise ValueError("Matrix is singular.")
        # Subtract dot product of already-solved entries from y[i]
        s = U[i, i+1:] @ x[i+1:]
        x[i] = (y[i] - s) / U[i, i]
        
    return x


def chol_solve(A, b):
    """Solve Ax = b for symmetric positive-definite matrix A using Cholesky."""
    A = np.asarray(A, dtype=float)
    L = np.linalg.cholesky(A)
    
    # A = L @ L.T  =>  L @ (L.T @ x) = b
    y = forward_sub(L, b)
    x = back_sub(L.T, y)
    return x


def logdet_chol(A):
    """Compute log(det(A)) for symmetric positive-definite matrix A."""
    A = np.asarray(A, dtype=float)
    L = np.linalg.cholesky(A)
    
    # det(A) = det(L)^2 = (prod(diag(L)))^2  =>  log(det(A)) = 2 * sum(log(diag(L)))
    return 2.0 * np.sum(np.log(np.diag(L)))


def mvn_sample(mu, Sigma, eps):
    """
    Transform standard normal noise eps ~ N(0, I) into samples from N(mu, Sigma).
    Supports single vector eps of shape (d,) or batch of samples (d, k) / (k, d).
    """
    mu = np.asarray(mu, dtype=float)
    Sigma = np.asarray(Sigma, dtype=float)
    eps = np.asarray(eps, dtype=float)
    
    L = np.linalg.cholesky(Sigma)
    
    # Handle 1D single sample (d,) or column-stacked samples (d, N)
    if eps.ndim == 1 or eps.shape[0] == mu.shape[0]:
        return mu.reshape(-1, 1) + L @ eps if eps.ndim == 2 else mu + L @ eps
    # Handle row-stacked samples (N, d)
    else:
        return mu + eps @ L.T
