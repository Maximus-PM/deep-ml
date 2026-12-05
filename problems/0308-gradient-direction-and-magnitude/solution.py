import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent
    """
    n=np.sum(np.array(gradient)**2)**0.5
    d,dd=0,0
    if(n==0.0):
        d,dd=[0,0],[0,0]
    else:
        d=np.array(gradient)/n
        dd=-d
    
    return {
        'magnitude':n,
        'direction':d,
        'descent_direction':dd
    }
    # Your code here
    pass