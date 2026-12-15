def huber_loss(y_true, y_pred, delta=1.0):
    """
    Compute the Huber Loss between true and predicted values.

    Args:
        y_true (float | list[float]): Ground truth values
        y_pred (float | list[float]): Predicted values
        delta (float): Transition threshold between MSE and MAE behavior

    Returns:
        float: Average Huber loss
    """
    L=[]
    # Your code here
    if(type(y_true)==float):
        a=abs(y_pred-y_true)
        if(a<=delta):
            return (1/2*a**2)
        else:
            return (delta*(a-0.5*delta))
    for yt,yp in zip(y_true,y_pred):
        a=abs(yt-yp)
        if(a<=delta):
            L.append(1/2*a**2)
        else:
            L.append(delta*(a-0.5*delta))
    return sum(L)/len(L)
    pass