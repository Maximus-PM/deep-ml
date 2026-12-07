import numpy as np

def triu_ones(n):
    idx = np.arange(n)
    return (idx[:, None] <= idx[None, :]).astype(float)
