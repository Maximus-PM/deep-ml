def best_guess(readings, wobbles):
    # readings: what each thermometer says, in degrees
    # wobbles: how much each one typically misses by
    # return one best estimate of the temperature
    s=0
    s2=0
    for i in range(len(readings)):
        s+=readings[i]/wobbles[i]**2
        s2+=1/wobbles[i]**2
    return s/s2
