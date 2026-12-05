import numpy as np
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L

    """
    n=len(v)
    d= sum([L[i]*v[i] for i in range(n)])/sum([L[i]**2 for i in range(n)])
    return [d*i for i in L]
    pass
