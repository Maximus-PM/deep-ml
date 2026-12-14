import numpy as np

def partitioned_inverse(M, k):
    """Inverse of block matrix M = [[E, F], [G, H]] split at index k using Schur complement."""
    M = np.asarray(M, dtype=float)
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    H_inv = np.linalg.inv(H)
    S = E - F @ H_inv @ G          # Schur complement of H: M / H
    S_inv = np.linalg.inv(S)

    top_left = S_inv
    top_right = -S_inv @ F @ H_inv
    bottom_left = -H_inv @ G @ S_inv
    bottom_right = H_inv + H_inv @ G @ S_inv @ F @ H_inv

    return np.block([[top_left, top_right],
                     [bottom_left, bottom_right]])


def block_slogdet(M, k):
    """(sign, logabsdet) of M split at index k using det(M) = det(H) * det(M / H)."""
    M = np.asarray(M, dtype=float)
    E = M[:k, :k]
    F = M[:k, k:]
    G = M[k:, :k]
    H = M[k:, k:]

    # Schur complement of H: S = E - F @ H^{-1} @ G
    # Using np.linalg.solve(H, G) is cleaner and more stable than inv(H) @ G
    S = E - F @ np.linalg.solve(H, G)

    sign_H, logdet_H = np.linalg.slogdet(H)
    sign_S, logdet_S = np.linalg.slogdet(S)

    return sign_H * sign_S, logdet_H + logdet_S


import numpy as np

def bordered_inverse(A_inv, b, c):
    """
    Inverse of symmetric bordered matrix [[A, b], [b^T, c]]
    given A_inv = A^{-1}, 1D vector b, and scalar c.
    Raises ValueError if the bordered matrix is singular (s == 0).
    """
    A_inv = np.asarray(A_inv, dtype=float)
    b_col = np.asarray(b, dtype=float).reshape(-1, 1)

    A_inv_b = A_inv @ b_col
    s = float(c) - (b_col.T @ A_inv_b).item()

    if np.isclose(s, 0.0, atol=1e-12):
        raise ValueError("Bordered matrix is singular (Schur complement is zero).")

    top_left = A_inv + (A_inv_b @ A_inv_b.T) / s
    top_right = -A_inv_b / s
    bottom_left = -A_inv_b.T / s
    bottom_right = np.array([[1.0 / s]])

    return np.block([[top_left, top_right],
                     [bottom_left, bottom_right]])
