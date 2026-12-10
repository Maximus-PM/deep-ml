import numpy as np

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    """
    Compute entropy of P and cross-entropy between P and Q.
    
    Args:
        P: True probability distribution
        Q: Predicted probability distribution
    
    Returns:
        Tuple of (entropy H(P), cross-entropy H(P,Q))
    """
    p=np.array(P)
    q=np.array(Q)
    return (np.sum(-p[p>0]*np.log(p[p>0])),np.sum(-p*np.log(q[q>0])))
    # Your code here
    pass