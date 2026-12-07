import numpy as np

def settle(rule, start):
    pond = np.asarray(start, dtype=np.float64)
    
    # Power iteration: simulate forward until the proportions settle
    for _ in range(1000):
        next_pond = rule @ pond
        total = np.sum(next_pond)
        if total == 0:
            return np.zeros_like(pond), 0.0
        
        new_mix = next_pond / total
        # Stop early once the mix stops changing
        if np.allclose(new_mix, pond / np.sum(pond), atol=1e-12):
            growth = total / np.sum(pond)
            return new_mix, float(growth)
            
        pond = new_mix  # Re-normalize each step to prevent overflow/underflow
        
    next_pond = rule @ pond
    growth = np.sum(next_pond) / np.sum(pond)
    return next_pond / np.sum(next_pond), float(growth)
