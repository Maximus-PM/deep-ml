import numpy as np
def effect(paths):
    return sum(np.prod(path) for path in paths)
