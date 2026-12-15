import numpy as np


def matrix_rank(A: np.ndarray, tol: float = 1e-10) -> int:
    """Compute the rank of a matrix.

    Args:
        A: Input matrix of shape (m, n)
        tol: Tolerance for considering values as zero

    Returns:
        The rank of the matrix (integer)
    """
    M = np.array(A, dtype=float, copy=True)
    if M.size == 0:
        return 0

    m, n = M.shape
    rank = 0

    for col in range(n):
        if rank >= m:
            break

        # Find the row with the largest absolute value in the current column (partial pivoting)
        pivot_row = rank + np.argmax(np.abs(M[rank:, col]))
        pivot_val = M[pivot_row, col]

        # Skip column if all remaining entries are effectively zero
        if abs(pivot_val) <= tol:
            continue

        # Swap current row with pivot row
        if pivot_row != rank:
            M[[rank, pivot_row]] = M[[pivot_row, rank]]

        # Eliminate entries below the pivot
        factors = M[rank + 1 :, col] / pivot_val
        M[rank + 1 :, col:] -= factors[:, np.newaxis] * M[rank, col:]

        rank += 1

    return rank
