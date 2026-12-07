import numpy as np
import math

def edge(patch):
    # Horizontal gradient (change per pixel across 2-pixel distance)
    gx = np.mean(patch[:, 2] - patch[:, 0]) / 2.0
    
    # Vertical gradient (change per pixel across 2-pixel distance)
    gy = np.mean(patch[2, :] - patch[0, :]) / 2.0
    
    # Gradient magnitude (Euclidean distance)
    return math.sqrt(gx**2 + gy**2)
