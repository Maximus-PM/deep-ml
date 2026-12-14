import math

def wasted(true_chances, planned_chances):
    # true_chances: how often each outcome really happens (P)
    # planned_chances: the chances you set your questions up for (Q)
    # return the extra yes/no questions per outcome, on average (KL divergence)
    
    # Minimum possible questions on average: Entropy H(P)
    optimal = sum(-p * math.log2(p) for p in true_chances if p > 0)
    
    # Actual questions asked on average: Cross-Entropy H(P, Q)
    actual = sum(-p * math.log2(q) for p, q in zip(true_chances, planned_chances) if p > 0)
    
    return actual - optimal

