import numpy as np


def _clean_metric(value: float, tol: float = 1e-12) -> float:
    """Convert to Python float and clamp tiny negative rounding noise near 0."""
    val = float(value)
    if -tol < val < 0.0:
        return 0.0
    return val


def _entropy_probs(probs: np.ndarray, base: float) -> float:
    """Compute Shannon entropy in `base` units using 0 * log(0) = 0."""
    if base <= 0 or base == 1:
        raise ValueError("base must be positive and not equal to 1.")

    pos = probs[probs > 0.0]
    if pos.size == 0:
        return 0.0

    log_base = np.log(base)
    ent = -np.sum(pos * (np.log(pos) / log_base))
    return _clean_metric(ent)


def entropy_table(P, base: float = 2) -> dict:
    """
    Compute marginal, joint, conditional entropies, mutual information, and NMI
    from a nonnegative joint table/count matrix P with rows = X and columns = Y.
    """
    p_raw = np.asarray(P, dtype=np.float64)
    if p_raw.ndim != 2:
        raise ValueError(f"P must be 2D of shape (|X|, |Y|), got shape {p_raw.shape}.")
    if np.any(p_raw < 0.0):
        raise ValueError("P must contain nonnegative entries.")

    total = float(np.sum(p_raw))
    if total == 0.0:
        return {
            "H_X": 0.0,
            "H_Y": 0.0,
            "H_XY": 0.0,
            "H_X_given_Y": 0.0,
            "H_Y_given_X": 0.0,
            "I_XY": 0.0,
            "NMI": 0.0,
        }

    # Normalize raw counts or unnormalized weights into a joint probability distribution
    p_xy = p_raw / total
    p_x = np.sum(p_xy, axis=1)  # shape (|X|,)
    p_y = np.sum(p_xy, axis=0)  # shape (|Y|,)

    h_x = _entropy_probs(p_x, base)
    h_y = _entropy_probs(p_y, base)
    h_xy = _entropy_probs(p_xy, base)

    # Conditional entropies: H(Y|X) = H(X,Y) - H(X), H(X|Y) = H(X,Y) - H(Y)
    h_y_given_x = _clean_metric(h_xy - h_x)
    h_x_given_y = _clean_metric(h_xy - h_y)

    # Mutual information: I(X;Y) = H(X) + H(Y) - H(X,Y)
    i_xy = _clean_metric(h_x + h_y - h_xy)

    denom = min(h_x, h_y)
    nmi = 0.0 if denom == 0.0 else _clean_metric(i_xy / denom)

    return {
        "H_X": h_x,
        "H_Y": h_y,
        "H_XY": h_xy,
        "H_X_given_Y": h_x_given_y,
        "H_Y_given_X": h_y_given_x,
        "I_XY": i_xy,
        "NMI": nmi,
    }