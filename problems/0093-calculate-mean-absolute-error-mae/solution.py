import numpy as np

def mae(y_true, y_pred):
    """
    Calculate Mean Absolute Error between two arrays.

    Parameters:
        y_true (numpy.ndarray): Array of true values
        y_pred (numpy.ndarray): Array of predicted values

    Returns:
        float: Mean Absolute Error
    """
    # Write your code here
    if(y_pred.shape!=y_true.shape or y_true.size==0):
        raise ValueError
    mae=(1/y_true.size*np.sum(np.abs(y_pred-y_true)))
    return round(mae,3)

    pass