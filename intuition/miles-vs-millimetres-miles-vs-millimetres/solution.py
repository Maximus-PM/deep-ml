import numpy as np


def rescale(known, listings):
    col_min = np.min(known, axis=0)
    col_max = np.max(known, axis=0)
    span = col_max - col_min

    # Prevent division by zero if a column has identical values
    span = np.where(span == 0, 1.0, span)

    known_scaled = (known - col_min) / span
    listings_scaled = (listings - col_min) / span

    return known_scaled, listings_scaled
