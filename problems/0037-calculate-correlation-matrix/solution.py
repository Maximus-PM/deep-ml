import numpy as np

def calculate_correlation_matrix(X, Y=None):
    X = np.asarray(X, dtype=float)
    if Y is None:
        Y = X
    else:
        Y = np.asarray(Y, dtype=float)
        
    n = X.shape[0]
    
    # 1. Center each feature column by subtracting its mean
    X_centered = X - np.mean(X, axis=0)
    Y_centered = Y - np.mean(Y, axis=0)
    
    # 2. Compute sample covariance matrix: (n_features_X, n_features_Y)
    # Note: ddof=1 vs ddof=0 cancels out when dividing by stds using the same ddof
    cov = (X_centered.T @ Y_centered) / n
    
    # 3. Compute column-wise standard deviations and normalize via outer product
    std_X = np.std(X_centered, axis=0, ddof=0)
    std_Y = np.std(Y_centered, axis=0, ddof=0)
    
    return cov / np.outer(std_X, std_Y)
