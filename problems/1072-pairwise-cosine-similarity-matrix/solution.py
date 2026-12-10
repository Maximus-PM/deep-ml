import numpy as np

def pairwise_cosine_similarity(X):
    # Compute the L2 norm for each row, keeping 2D shape (n_samples, 1)
    norms = np.linalg.norm(X, axis=1, keepdims=True)
    
    # Normalize each row to unit length (avoiding division by zero if a row is all zeros)
    X_norm = np.where(norms == 0, 0, X / norms)
    
    # Compute pairwise dot products of unit vectors -> shape (n_samples, n_samples)
    return X_norm @ X_norm.T
