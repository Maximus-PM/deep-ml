import numpy as np


def careful_slope(xs, ys, caution=0.0):
    """
    Fits y = slope * x using L2-regularized least squares (Ridge) through the origin.
    
    Parameters:
        xs (array-like): Input feature values.
        ys (array-like): Target values.
        caution (float): Non-negative penalty (>= 0) shrinking the slope toward 0 
                         when evidence (sum of x^2) is small.
    Returns:
        float: The regularized slope.
    """
    if caution < 0:
        raise ValueError("caution must be >= 0")

    xs = np.asarray(xs, dtype=float)
    ys = np.asarray(ys, dtype=float)

    # if xs.shape != ys.shape:
    #     raise ValueError("xs and ys must have the same shape")
    # if xs.size == 0:
    #     raise ValueError("xs and ys cannot be empty")

    numerator = np.dot(xs, ys)
    denominator = np.dot(xs, xs) + caution

    # Handle the edge case where all x == 0 and caution == 0
    if denominator == 0:
        return 0.0

    return float(numerator / denominator)
