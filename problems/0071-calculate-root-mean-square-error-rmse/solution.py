
import numpy as np

def rmse(y_true, y_pred):
    # Write your code here
    if(y_pred.shape!=y_true.shape or y_true.size==0):
        raise ValueError
    rmse_res=(1/y_true.size*np.sum((y_pred-y_true)**2))**0.5
    return round(rmse_res,3)
