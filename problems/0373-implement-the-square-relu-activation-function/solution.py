import numpy as np

def square_relu(x: np.ndarray) -> dict:
    """
    Apply the Square ReLU activation function and compute its derivative.
    
    Args:
        x: Input numpy array of any shape
    
    Returns:
        Dictionary with 'output' and 'derivative' as numpy arrays
    """
    x = np.asarray(x)
    relu = np.maximum(0, x)
    return {
        'output': relu ** 2,
        'derivative': np.where(x > 0, 2 * x, 0.0)
    }
