import numpy as np

def chances(scores):
    s = np.asarray(scores, dtype=np.float64)
    e = np.exp(s - np.max(s))
    return e / np.sum(e)
