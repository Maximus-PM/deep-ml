import numpy as np

def chances(scores):
    scores = np.asarray(scores, dtype=np.float64)
    e = np.exp(scores - np.max(scores))
    return e / e.sum()
