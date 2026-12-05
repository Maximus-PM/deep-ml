def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    n=len(samples)
    return [(i,samples.count(i)/n) for i in set(samples)]
    pass