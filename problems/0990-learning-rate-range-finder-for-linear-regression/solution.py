import numpy as np

def lr_range_finder(X, y, w0, a, b, n_steps):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.array(w0, dtype=float, copy=True)
    
    n_samples = X.shape[0]
    lrs = np.logspace(a, b, num=n_steps)
    losses = []
    
    for lr in lrs:
        # Compute predictions and errors before the update
        preds = X @ w
        errors = preds - y
        
        # Gradient of MSE = (1 / N) * sum((Xw - y)^2) is (2 / N) * X.T @ (Xw - y)
        grad = (2.0 / n_samples) * (X.T @ errors)
        w -= lr * grad
        
        # Compute and store MSE loss after the update
        updated_errors = (X @ w) - y
        mse = float(np.mean(updated_errors ** 2))
        losses.append(mse)
        
    return losses
