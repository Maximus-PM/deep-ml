import numpy as np
from scipy.optimize import linprog

def lad_fit(X, y):
    """
    Fit Least Absolute Deviations (L1) regression via linear programming.
    Minimizes sum(|y - X @ beta|).
    """
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    n, p = X.shape

    # Variables: [beta_0, ..., beta_{p-1}, u_0, ..., u_{n-1}]
    # Objective: minimize sum(u_i)
    c = np.concatenate([np.zeros(p), np.ones(n)])

    # Constraints:
    #  X @ beta - u <=  y
    # -X @ beta - u <= -y
    I_n = np.eye(n)
    A_ub = np.block([
        [ X, -I_n],
        [-X, -I_n]
    ])
    b_ub = np.concatenate([y, -y])

    # Bounds: beta is unrestricted (None, None); u >= 0 (0, None)
    bounds = [(None, None)] * p + [(0, None)] * n

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    if not res.success:
        raise RuntimeError(f"Linear program failed to converge: {res.message}")

    return res.x[:p]


def huber_fit(X, y, delta=1.35, n_iter=50):
    """
    Fit Huber regression via Iteratively Reweighted Least Squares (IRLS).
    """
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)

    # Initialize beta with Ordinary Least Squares (OLS)
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)

    for _ in range(n_iter):
        residuals = y - X @ beta
        abs_res = np.abs(residuals)

        # Huber weights: 1 for |r| <= delta, delta / |r| for |r| > delta
        weights = np.where(abs_res <= delta, 1.0, delta / np.maximum(abs_res, 1e-12))

        # Solve weighted least squares: (X.T @ W @ X) beta = X.T @ W @ y
        # Scaling X and y by sqrt(weights) avoids forming an n x n diagonal matrix
        sqrt_w = np.sqrt(weights)
        X_w = X * sqrt_w[:, np.newaxis]
        y_w = y * sqrt_w

        beta_new, _, _, _ = np.linalg.lstsq(X_w, y_w, rcond=None)

        # Early stop if converged
        if np.allclose(beta, beta_new, rtol=1e-7, atol=1e-9):
            beta = beta_new
            break
        beta = beta_new

    return beta
