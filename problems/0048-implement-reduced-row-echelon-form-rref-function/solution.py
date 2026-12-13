import numpy as np


def rref(matrix, tol=1e-12):
  """
    Computes the Reduced Row Echelon Form (RREF) of a 2D matrix.
    
    :param matrix: Input 2D array-like matrix (m x n)
    :param tol: Tolerance for treating floating-point values as zero
    :return: 2D NumPy array in RREF
    """
  M = np.array(matrix, dtype=float, copy=True)
  rows, cols = M.shape
  pivot_row = 0

  for col in range(cols):
    if pivot_row >= rows:
      break

    # 1. Partial Pivoting: find row with largest absolute value in current column
    max_row = pivot_row + np.argmax(np.abs(M[pivot_row:, col]))

    # If the column is all zeros from pivot_row down, move to next column
    if np.abs(M[max_row, col]) <= tol:
      M[pivot_row:, col] = 0.0
      continue

    # 2. Swap current pivot_row with max_row
    if max_row != pivot_row:
      M[[pivot_row, max_row]] = M[[max_row, pivot_row]]

    # 3. Scale the pivot row so the leading entry (pivot) becomes 1.0
    M[pivot_row] = M[pivot_row] / M[pivot_row, col]

    # 4. Eliminate all other entries in the current column (above and below)
    for r in range(rows):
      if r != pivot_row and np.abs(M[r, col]) > tol:
        M[r] -= M[r, col] * M[pivot_row]

    pivot_row += 1

  # Clean up floating-point noise (e.g., -0.0 or 1e-16)
  M[np.abs(M) <= tol] = 0.0
  return M
