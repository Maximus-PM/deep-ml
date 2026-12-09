import numpy as np


def true_distances(mask: np.ndarray) -> dict[str, list]:
    """Compute steps since last True ('prev') and until next True ('next')."""
    mask = np.asarray(mask, dtype=bool)
    n = mask.shape[-1]

    if n == 0:
        empty = [] if mask.ndim == 1 else [[] for _ in range(mask.shape[0])]
        return {"prev": empty, "next": [row[:] for row in empty] if mask.ndim == 2 else []}

    idx = np.arange(n)

    # 1. Steps since previous True
    prev_indices = np.where(mask, idx, -1)
    last_true = np.maximum.accumulate(prev_indices, axis=-1)
    prev_dist = np.where(last_true == -1, -1, idx - last_true)

    # 2. Steps until next True
    next_indices = np.where(mask, idx, n)
    next_true = np.minimum.accumulate(next_indices[..., ::-1], axis=-1)[..., ::-1]
    next_dist = np.where(next_true == n, -1, next_true - idx)

    return {
        "prev": prev_dist.tolist(),
        "next": next_dist.tolist(),
    }
