import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    readings.sort()
    n=len(readings)
    if (n%2==0):
        m=(readings[n//2-1]+readings[n//2])/2
    else:
        m=readings[n//2]
    gap = np.median(np.abs(np.array(readings) - m))
    return (value-m)/gap