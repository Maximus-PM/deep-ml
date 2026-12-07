import numpy as np

def long_run_shares(tomorrow):
    # Transpose because tomorrow[i][j] transitions row i -> col j
    vals, vecs = np.linalg.eig(np.asarray(tomorrow, dtype=np.float64).T)
    
    # Find the eigenvalue closest to 1 (the dominant eigenvalue)
    top = np.argmin(np.abs(vals - 1.0))
    
    # Extract its eigenvector and normalize so shares sum to 1
    shares = np.real(vecs[:, top])
    return shares / np.sum(shares)

