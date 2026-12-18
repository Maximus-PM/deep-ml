import numpy as np

def weights(labels):
    classes, counts = np.unique(labels, return_counts=True)
    class_weight = len(labels) / (len(classes) * counts)
    return class_weight[np.searchsorted(classes, labels)]
