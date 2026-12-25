import numpy as np


def matrix_image(A, tol=1e-9):
  A = np.asarray(A, dtype=float)
  M = A.copy()
  rows, cols = M.shape

  pivot_cols = []
  r = 0  # Current pivot row

  for c in range(cols):
    if r >= rows:
      break

    # Partial pivoting: find the row with the largest absolute value in column c
    max_row = r + np.argmax(np.abs(M[r:, c]))

    # If the largest value is effectively zero, this column has no pivot
    if abs(M[max_row, c]) <= tol:
      continue

    # Swap the current row with the max_row
    M[[r, max_row]] = M[[max_row, r]]
    pivot_cols.append(c)

    # Eliminate entries below the pivot
    factors = M[r + 1 :, c] / M[r, c]
    M[r + 1 :, c:] -= np.outer(factors, M[r, c:])

    r += 1

  # Return the original columns of A corresponding to the pivot indices
  return A[:, pivot_cols]
