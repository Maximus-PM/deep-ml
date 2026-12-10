def hard_sigmoid(x: float) -> float:
    """
    Implements the Hard Sigmoid activation function.

    Args:
        x (float): Input value

    Returns:
        float: The Hard Sigmoid of the input
    """
    # Your code here
    if(abs(x)>2.5):
        if(x>0):
            return 1
        else:
            return 0
    else:
        return 0.2*x+0.5
    pass