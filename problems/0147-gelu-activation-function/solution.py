import numpy as np
import math
def GeLU(x: np.ndarray) -> np.ndarray:
    # Your code here
    return 0.5*x*(1+np.tanh((2/math.pi)**0.5*(x+0.044715*x**3)))
    pass