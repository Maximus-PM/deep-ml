import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    # Your code here
    l=[a[0]]
    l.extend([a[i]-a[i-1] for i in range(1,len(a))])
    return l
    pass
