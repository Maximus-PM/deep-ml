import numpy as np

def chances(scores, temperature):
    # 1. Scale scores by dividing by temperature
    scaled = np.asarray(scores, dtype=np.float64) / temperature
    
    # 2. Apply numerically stable softmax
    e = np.exp(scaled - np.max(scaled))
    return e / np.sum(e)
