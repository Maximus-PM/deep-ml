import numpy as np
def cramers_rule(A, b):
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)
    
    det_A = np.linalg.det(A)
    if np.isclose(det_A, 0):
        return -1  # System has no unique solution
        
    solution = []
    for i in range(len(A)):
        A_i = A.copy()          # Make a fresh copy of A
        A_i[:, i] = b           # Replace column i with vector b
        x_i = np.linalg.det(A_i) / det_A
        solution.append(float(x_i))  # float() removes np.float64(...) wrapper
        
    return solution