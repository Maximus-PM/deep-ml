def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    s=0
    d=0
    for i in range(len(arrow)):
        s+=arrow[i]*direction[i]
        d+=pow(direction[i],2)
    return s/pow(d,0.5)
