import numpy as np

def similarity(search, doc):
    # search: what someone typed, doc: a document
    # both count words: [cat, dog, fish]
    # "cat cat fish" -> np.array([2., 0., 1.])
    # Return one number. Higher means more similar.
    s=sum([i**2 for i in search])**0.5
    n=sum([i**2 for i in doc])**0.5
    return search@doc.T/(n*s)
