import numpy as np
import math
def rotation_layer(X, angle):
    return (np.array(X))@np.array([[math.cos(angle) , math.sin(angle)]
    ,[-math.sin(angle),math.cos(angle)]]).tolist()