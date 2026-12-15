import numpy as np

def smooth_l1(pred, target, beta=1.0, reduction='mean'):
    """
    Elementwise Smooth L1 loss.

    Args:
        pred, target: arrays of the same shape
        beta: transition point between the quadratic and linear branches (> 0)
        reduction: 'mean', 'sum', or 'none'

    Returns:
        float for 'mean'/'sum', array for 'none'
    """
    # Your code here
    if(beta<=0):
        raise ValueError
    a=np.abs(np.array(pred)-np.array(target))
    a=np.where(a<beta,0.5*a**2/beta,a-0.5*beta)
    if(reduction=='mean'):
        return np.mean(a)
    elif(reduction=='sum'):
        return np.sum(a)
    elif(reduction=='none'):
        return a
    else:
        raise ValueError
    pass
