import math
def activation_derivatives(x: float) -> dict[str, float]:
    """
    Compute the derivatives of Sigmoid, Tanh, and ReLU at a given point x.
    
    Args:
        x: Input value
        
    Returns:
        Dictionary with keys 'sigmoid', 'tanh', 'relu' and their derivative values
    """
    # Your code here
    sig=1/(1+math.exp(-x))
    if(x>0):
        rel=1
    else:
        rel=0
    return {
        'sigmoid': sig*(1-sig), 
        'tanh': 1-math.tanh(x)**2
        , 'relu':rel
    }
    pass