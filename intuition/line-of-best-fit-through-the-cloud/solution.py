def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    return sum([ys[i]*xs[i] for i in range(len(xs))])/sum([xs[i]**2 for i in range(len(xs))])
    pass
