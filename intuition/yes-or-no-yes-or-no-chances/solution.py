import numpy as np
import math
def chance_yes(score):
    # score: one number, positive leans yes, negative leans no
    # return the chance of yes
    return 1/(1+math.exp(-score))
    pass
