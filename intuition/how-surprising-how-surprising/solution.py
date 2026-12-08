import math

def uncertainty(chances):
    # Shannon entropy in bits: -sum(p * log2(p)) for p > 0
    return -sum(p * math.log2(p) for p in chances if p > 0)
