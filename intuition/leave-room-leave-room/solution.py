import numpy as np
def safety(points, labels, line):
    # points: [x, y] for each animal
    # labels: +1 for a sheep, -1 for a goat
    # line: [w1, w2, b], the fence w1*x + w2*y + b = 0 (positive side = sheep)
    # return how safely the fence separates them, negative if any are on the wrong side
    s = ((np.array(points) @ np.array(line[:2]) + line[2]) *np.array(labels)) / np.linalg.norm(line[:2])
    return np.min(s)
    pass
