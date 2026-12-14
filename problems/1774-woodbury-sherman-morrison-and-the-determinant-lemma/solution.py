import numpy as np

def woodbury_solve(sigma_diag, X, B):
    """
    Solve (diag(sigma_diag) + X @ X.T) @ Y = B using the Woodbury matrix identity
    without forming the full n x n matrix.
    """
    sigma_diag = np.asarray(sigma_diag, dtype=float)
    X = np.asarray(X, dtype=float)
    B = np.asarray(B, dtype=float)

    if np.any(np.isclose(sigma_diag, 0.0, atol=1e-12)):
        raise ValueError("sigma_diag cannot contain zeros.")

    # D^{-1} = diag(1 / sigma_diag)
    d_inv = 1.0 / sigma_diag
    
    # Compute D^{-1} @ X and D^{-1} @ B via broadcasting (O(nk) instead of O(n^2))
    d_inv_X = d_inv[:, None] * X
    d_inv_B = d_inv[:, None] * B if B.ndim == 2 else d_inv * B

    # Capacitance matrix: C = I_k + X^T D^{-1} X (size k x k)
    k = X.shape[1]
    cap = np.eye(k) + X.T @ d_inv_X

    if np.isclose(np.linalg.det(cap), 0.0, atol=1e-12):
        raise ValueError("Capacitance matrix is singular.")

    # Y = D^{-1} B - D^{-1} X (I_k + X^T D^{-1} X)^{-1} X^T D^{-1} B
    rhs = X.T @ d_inv_B
    correction = d_inv_X @ np.linalg.solve(cap, rhs)
    return d_inv_B - correction


def sherman_morrison(A_inv, u, v):
    """
    Compute (A + u @ v.T)^{-1} given A_inv = A^{-1} and 1D vectors u, v.
    Raises ValueError if the updated matrix is singular (1 + v^T A^{-1} u == 0).
    """
    A_inv = np.asarray(A_inv, dtype=float)
    u = np.asarray(u, dtype=float).ravel()
    v = np.asarray(v, dtype=float).ravel()

    A_inv_u = A_inv @ u
    v_A_inv = v @ A_inv
    denom = 1.0 + float(v @ A_inv_u)

    if np.isclose(denom, 0.0, atol=1e-12):
        raise ValueError("Updated matrix is singular (1 + v^T A^{-1} u == 0).")

    return A_inv - np.outer(A_inv_u, v_A_inv) / denom


def logdet_rank_one_update(logdet_A, A_inv, u, v):
    """
    Compute log(det(A + u @ v.T)) given logdet_A = log(det(A)), A_inv = A^{-1}, and vectors u, v.
    Raises ValueError if the updated determinant is non-positive (1 + v^T A^{-1} u <= 0).
    """
    A_inv = np.asarray(A_inv, dtype=float)
    u = np.asarray(u, dtype=float).ravel()
    v = np.asarray(v, dtype=float).ravel()

    factor = 1.0 + float(v @ (A_inv @ u))

    if factor <= 1e-12:
        raise ValueError("Updated determinant must be strictly positive (1 + v^T A^{-1} u <= 0).")

    return float(logdet_A) + float(np.log(factor))

