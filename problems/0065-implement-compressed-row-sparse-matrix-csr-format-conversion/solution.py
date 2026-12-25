import numpy as np

def compressed_row_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix to its Compressed Row Sparse (CSR) representation.

    :param dense_matrix: 2D list representing a dense matrix
    :return: A tuple containing (values array, column indices array, row pointer array)
    """
    D = np.array(dense_matrix)
    
    # Find row and column indices of non-zero elements in row-major order
    rows, cols = np.nonzero(D)
    
    # Extract the non-zero values
    v = D[rows, cols]
    
    # Column indices are directly given by cols
    c = cols
    
    # Count non-zeros per row, prepend 0, and take the cumulative sum for row pointers
    row_counts = np.count_nonzero(D, axis=1)
    r = np.concatenate(([0], np.cumsum(row_counts)))
    
    return (v.tolist(), c.tolist(), r.tolist())
