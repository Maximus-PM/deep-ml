import numpy as np

def conjugate_gradient(A, b, n, x0=None, tol=1e-8):
    """
    Solve the system Ax = b using the Conjugate Gradient method.

    :param A: Symmetric positive-definite matrix
    :param b: Right-hand side vector
    :param n: Maximum number of iterations
    :param x0: Initial guess for solution (default is zero vector)
    :param tol: Convergence tolerance
    :return: Solution vector x
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    
    if x0 is None:
        x = np.zeros_like(b)
    else:
        x = np.array(x0, dtype=float, copy=True)
        
    r = b - A @ x
    p = r.copy()
    
    for _ in range(n):
        if np.linalg.norm(r) < tol:
            break
            
        rs_old = np.dot(r, r) if r.ndim == 1 else (r.T @ r).item()
        pAp = np.dot(p, A @ p) if p.ndim == 1 else (p.T @ A @ p).item()
        
        a = rs_old / pAp
        x = x + a * p
        r1 = r - a * (A @ p)
        
        if np.linalg.norm(r1) < tol:
            r = r1
            break
            
        rs_new = np.dot(r1, r1) if r1.ndim == 1 else (r1.T @ r1).item()
        bet = rs_new / rs_old
        
        p = r1 + bet * p
        r = r1
        
    return x

