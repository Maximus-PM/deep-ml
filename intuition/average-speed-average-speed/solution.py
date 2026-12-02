def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    s=0
    for i in range(len(speeds)):
        s+=1/speeds[i]
    return len(speeds)/s
