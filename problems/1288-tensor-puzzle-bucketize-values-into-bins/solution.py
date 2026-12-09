import numpy as np

def bucketize(v: np.ndarray, boundaries: np.ndarray) -> np.ndarray:
    """Return bucket indices for v given sorted boundaries."""
    l=[]
    for i in range(len(v)):
        if(v[i]<boundaries[0]):
            l.append(0)
        elif (v[i]>=boundaries[-1]):
            l.append(len(boundaries))
        else:
            for j in range(1,len(boundaries)):
                if (boundaries[j-1]<=v[i] and v[i]<boundaries[j]):
                    l.append(j)
            pass
    return l

