def mp_fires(fired, exc, inh, theta):
    """Return 1 if a McCulloch-Pitts neuron fires given which inputs fired, else 0."""
    # Check if any active input has an inhibitory connection (absolute inhibition)
    for f, i in zip(fired, inh):
        if f == 1 and i == 1:
            return 0
            
    # Sum only the active excitatory inputs
    s = sum(f * e for f, e in zip(fired, exc))
    
    return 1 if s >= theta else 0
