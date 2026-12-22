import numpy as np

def bucket_percentile(edges, counts, p):
    """Return the p-th percentile estimated from histogram bucket counts, or None if empty."""
    edges = np.asarray(edges, dtype=float)
    counts = np.asarray(counts, dtype=float)

    total = np.sum(counts)
    if total <= 0 or len(counts) == 0:
        return None

    # For p == 0, return the lower edge of the first non-empty bucket
    if p <= 0:
        first_non_empty = int(np.argmax(counts > 0))
        return float(edges[first_non_empty])

    target = total * (p / 100.0)
    cum_counts = np.cumsum(counts)

    # side="left" ensures target > 0 skips leading empty buckets (where cum_counts == 0)
    # and stops at the last non-empty bucket when p == 100
    idx = int(np.searchsorted(cum_counts, target, side="left"))
    idx = min(idx, len(counts) - 1)

    prev_cum = cum_counts[idx - 1] if idx > 0 else 0.0
    bucket_count = counts[idx]

    if bucket_count == 0:
        return float(edges[idx])

    fraction = (target - prev_cum) / bucket_count
    return float(edges[idx] + fraction * (edges[idx + 1] - edges[idx]))
