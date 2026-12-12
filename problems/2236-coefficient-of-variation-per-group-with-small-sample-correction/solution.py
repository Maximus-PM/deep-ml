import numpy as np

def grouped_cv(values, groups):
    """Return {group: bias-corrected coefficient of variation or None}."""
    values = np.asarray(values, dtype=float)
    groups = np.asarray(groups)
    
    result = {}
    for g in np.unique(groups):
        xn = values[groups == g]
        n = len(xn)
        mean = np.mean(xn)
        
        if n < 2 or mean == 0:
            result[g.item() if hasattr(g, "item") else g] = None
        else:
            std = np.std(xn, ddof=1)
            cv = (std / abs(mean)) * (1 + 1 / (4 * n))
            result[g.item() if hasattr(g, "item") else g] = float(cv)
            
    return result


