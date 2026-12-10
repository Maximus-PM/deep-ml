import numpy as np

def mutual_information(joint_prob: list[list[float]]) -> float:
    P_xy = np.asarray(joint_prob, dtype=float)
    
    # Marginal distributions P(X) and P(Y)
    P_x = np.sum(P_xy, axis=1)  # sum across columns
    P_y = np.sum(P_xy, axis=0)  # sum across rows
    
    # Product of marginals P(X) * P(Y) as a 2D matrix
    P_x_P_y = np.outer(P_x, P_y)
    
    # Only compute where P(X, Y) > 0 to avoid log(0)
    mask = P_xy > 0
    return float(np.sum(P_xy[mask] * np.log(P_xy[mask] / P_x_P_y[mask])))
