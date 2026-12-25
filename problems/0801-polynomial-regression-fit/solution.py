import numpy as np

def fit_polynomial(x, y, degree):
    """
    Fit a polynomial of the given degree to (x, y) by least squares.

    Args:
        x: list/array of input values, length n
        y: list/array of target values, length n
        degree: non-negative integer, the polynomial degree

    Returns:
        List of coefficients [c_0, c_1, ..., c_degree] in increasing power order.
    """
    X=np.array([[v**i for i in range(degree+1)] for v in x])
    Y=np.array(y)
    c=np.linalg.inv(X.T@X)@X.T@Y
    return c
