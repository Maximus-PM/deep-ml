import numpy as np

def sgd_update(X: np.ndarray, y: np.ndarray, weights: np.ndarray, learning_rate: float, n_iter: int) -> list:
    w = np.array(weights, dtype=float, copy=True)
    n_samples = X.shape[0]
    
    for i in range(n_iter):
        idx = i % n_samples
        x_i = X[idx]
        y_i = y[idx]
        
        error = (x_i @ w) - y_i
        grad = 2 * error * x_i
        w = w - learning_rate * grad
        
    return w.tolist()
