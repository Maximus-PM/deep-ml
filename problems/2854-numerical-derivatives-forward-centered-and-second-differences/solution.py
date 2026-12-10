import math


def _validate_inputs(dx, method):
    if dx <= 0:
        raise ValueError("dx must be positive")
    if method not in ("forward", "centered"):
        raise ValueError("method must be 'forward' or 'centered'")


def first_derivative(f, x, dx, method="centered"):
    """Forward or centered difference estimate of f'(x), as an unrounded float."""
    _validate_inputs(dx, method)
    if method == "centered":
        return float((f(x + dx) - f(x - dx)) / (2 * dx))
    return float((f(x + dx) - f(x)) / dx)


def second_derivative(f, x, dx, method="centered"):
    """Forward (two steps right) or centered estimate of f''(x), as an unrounded float."""
    _validate_inputs(dx, method)
    if method == "centered":
        return float((f(x + dx) - 2 * f(x) + f(x - dx)) / (dx ** 2))
    return float((f(x + 2 * dx) - 2 * f(x + dx) + f(x)) / (dx ** 2))


def observed_order(f, x, exact, dx, method="centered", derivative=1):
    """log2 of the error ratio between steps dx and dx/2, rounded to 2 decimals; None if the method is exact."""
    _validate_inputs(dx, method)
    if derivative == 1:
        approx_fn = first_derivative
    elif derivative == 2:
        approx_fn = second_derivative
    else:
        raise ValueError("derivative must be 1 or 2")

    e1 = abs(approx_fn(f, x, dx, method=method) - exact)
    e2 = abs(approx_fn(f, x, dx / 2, method=method) - exact)

    if e1 < 1e-9 or e2 < 1e-9:
        return None

    return float(round(math.log2(e1 / e2), 2))
