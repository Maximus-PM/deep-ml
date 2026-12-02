def spread(values):
    # values: a list of numbers
    # return how spread out they are (0 if all the same)
    av=sum(values)/len(values)
    s=0
    for i in values:
        s+=pow((i-av),2)
    return pow(s/len(values),0.5)
