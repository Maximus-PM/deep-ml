import numpy as np

def keep_dims(points, labels, top_k=3):
    p = np.asarray(points, dtype=float)
    l = np.asarray(labels, dtype=float)
    
    # Center both points (per column) and labels
    p_centered = p - p.mean(axis=0)
    l_centered = l - l.mean()
    
    # Compute Pearson correlation for all 300 columns at once
    numerator = p_centered.T @ l_centered
    denominator = np.linalg.norm(p_centered, axis=0) * np.linalg.norm(l_centered)
    
    # Avoid division by zero for constant columns
    corr = np.divide(numerator, denominator, out=np.zeros_like(numerator), where=denominator != 0)
    
    # Return indices of the top_k most correlated columns
    top_indices = np.argsort(np.abs(corr))[::-1][:top_k]
    return sorted(top_indices.tolist())

