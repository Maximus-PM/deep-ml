import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    arr = np.asarray(data, dtype=float)
    n = len(arr)
    
    # Mean & Median
    mean = float(np.mean(arr))
    median = float(np.median(arr))
    
    # Mode (using np.unique to avoid needing scipy)
    values, counts = np.unique(arr, return_counts=True)
    mode = float(values[np.argmax(counts)])
    
    # Variance & Standard Deviation (population: ddof=0; change to ddof=1 if sample is required)
    variance = float(np.var(arr, ddof=0))
    std_dev = float(np.std(arr, ddof=0))
    
    # Percentiles & IQR
    p25, p50, p75 = [float(p) for p in np.percentile(arr, [25, 50, 75])]
    iqr = float(p75 - p25)
    
    return {
        "mean": mean,
        "median": median,
        "mode": mode,
        "variance": variance,
        "standard_deviation": std_dev,
        "25th_percentile": p25,
        "50th_percentile": p50,
        "75th_percentile": p75,
        "interquartile_range": iqr
    }
