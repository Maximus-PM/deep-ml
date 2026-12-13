import numpy as np


def gaussian_elimination(A, b):
  """
    Solves the system Ax = b using Gaussian Elimination with partial pivoting.
    
    :param A: Coefficient matrix (n x n)
    :param b: Right-hand side vector (n,) or (n x 1)
    :return: Solution vector x (1D NumPy array of shape (n,))
    """
  # Convert inputs to float arrays to avoid integer division truncation
  A = np.array(A, dtype=float)
  b = np.array(b, dtype=float).reshape(-1, 1)

  n = len(b)
  # Combine A and b horizontally (axis=1) into an augmented matrix
  aug = np.hstack((A, b))

  # Forward Elimination with Partial Pivoting
  for i in range(n):
    # 1. Partial Pivoting: find row with largest absolute value in column i
    max_row = i + np.argmax(np.abs(aug[i:, i]))

    # Swap the current row with the pivot row
    if max_row != i:
      aug[[i, max_row]] = aug[[max_row, i]]

    # Check for singular or nearly singular matrix
    if np.isclose(aug[i, i], 0.0):
      raise ValueError("Matrix is singular or nearly singular.")

    # 2. Eliminate entries below the pivot
    for j in range(i + 1, n):
      factor = aug[j, i] / aug[i, i]
      aug[j, i:] -= factor * aug[i, i:]

  # Back Substitution
  x = np.zeros(n, dtype=float)
  for i in range(n - 1, -1, -1):
    x[i] = (aug[i, -1] - np.dot(aug[i, i + 1 : n], x[i + 1 : n])) / aug[i, i]

  return x




        
