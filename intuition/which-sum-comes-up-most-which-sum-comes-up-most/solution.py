def chance_of_total(total, sides_a, sides_b):
    # total: the sum the two dice should add up to
    # sides_a, sides_b: how many faces each die has (6 for an ordinary die), numbered from 1
    # return the chance that one roll of the two dice adds up to total
    return [x+y for x in range(1,sides_a+1) for y in range(1,1+sides_b)].count(total)/(sides_a*sides_b)
    pass
