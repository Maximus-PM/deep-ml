import numpy as np

def cross_product(a, b):
    # Your code here
    return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(len(a))]