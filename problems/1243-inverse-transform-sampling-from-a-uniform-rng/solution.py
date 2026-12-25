import math

def inverse_transform_exponential(u_samples, rate):
    # u_samples: list of floats in [0, 1)
    # rate: positive float
    # return: list of floats
    return [-math.log(1-u)/rate for u in u_samples]
    pass