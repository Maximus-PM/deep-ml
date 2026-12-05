import numpy as np

def online_simple_regression(xs, ys):
    n = len(xs)
    res = np.zeros((n, 2), dtype=float)
    
    mean_x = 0.0
    mean_y = 0.0
    Cxx = 0.0  # Sum of squared deviations of x
    Cxy = 0.0  # Sum of cross-deviations of x and y

    for i in range(n):
        x = xs[i]
        y = ys[i]
        k = i + 1

        # Welford's incremental mean and covariance update
        dx = x - mean_x
        dy = y - mean_y
        mean_x += dx / k
        mean_y += dy / k
        
        Cxx += dx * (x - mean_x)
        Cxy += dx * (y - mean_y)

        # Handle Cxx == 0 (first point or identical x values)
        if Cxx == 0:
            w1 = 0.0
        else:
            w1 = Cxy / Cxx
            
        w0 = mean_y - w1 * mean_x
        res[i] = [w0, w1]

    return res
