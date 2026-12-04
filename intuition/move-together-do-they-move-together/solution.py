def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    xa=sum(xs)/len(xs)
    ya=sum(ys)/len(ys)
    s=0
    for i in range(len(xs)):
        s+=(xa-xs[i])*(ya-ys[i])
    s2=sum([(x-xa)**2 for x in xs])
    s3=sum([(y-ya)**2 for y in ys])
    
    return s/(s2**0.5*s3**0.5)
