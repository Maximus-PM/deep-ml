import numpy as np

def mini_batch_gd_step(X: np.ndarray, y: np.ndarray, weights: np.ndarray, bias: float, batch_indices: list, lr: float) -> np.ndarray:
    """
    Perform one mini-batch gradient descent update step for linear regression with MSE loss.
    Returns a 1D array of length D+1: updated weights followed by updated bias.
    """
    X_batch = X[batch_indices]
    y_batch = y[batch_indices]
    m = len(batch_indices)
    
    # Predictions and error
    yh = X_batch @ weights + bias
    e = yh - y_batch
    
    # Gradients for MSE: (1/m) * sum((yh - y)^2)
    del_L = (2 / m) * (X_batch.T @ e)
    del_Lb = (2 / m) * np.sum(e)
    
    # Update parameters and return as a 1D NumPy array
    new_weights = weights - lr * del_L
    new_bias = bias - lr * del_Lb
    
    return np.append(new_weights, new_bias)

