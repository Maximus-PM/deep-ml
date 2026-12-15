
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    ssr=np.sum((y_pred-y_true)**2)
    y_n=sum(y_true)/len(y_true)
    sst=np.sum((y_pred-y_n)**2)
    if(sst==0):
        return 0
    pass
    return 1-ssr/sst
