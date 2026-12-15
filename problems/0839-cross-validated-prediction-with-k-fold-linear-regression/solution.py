import numpy as np

def cross_val_predict(X, y, k):
    """
    Return out-of-fold predictions for every sample using k-fold
    cross-validation with a linear regression model (with intercept).
    """
    X = np.asarray(X)
    y = np.asarray(y)
    
    # Ensure X is 2D even if a single feature (1D array) is passed
    if X.ndim == 1:
        X = X[:, np.newaxis]
        
    n_samples = X.shape[0]
    predictions = np.empty(n_samples, dtype=float)
    
    # Prepend a column of ones for the intercept term
    X_aug = np.column_stack([np.ones(n_samples), X])
    
    # Partition indices into k contiguous folds
    folds = np.array_split(np.arange(n_samples), k)
    
    for val_idx in folds:
        # Build boolean mask for training samples
        train_mask = np.ones(n_samples, dtype=bool)
        train_mask[val_idx] = False
        
        X_train, y_train = X_aug[train_mask], y[train_mask]
        X_val = X_aug[val_idx]
        
        # Solve least squares: w = argmin ||X_train @ w - y_train||_2
        w, _, _, _ = np.linalg.lstsq(X_train, y_train, rcond=None)
        
        # Store out-of-fold predictions
        predictions[val_idx] = X_val @ w
        
    return predictions
