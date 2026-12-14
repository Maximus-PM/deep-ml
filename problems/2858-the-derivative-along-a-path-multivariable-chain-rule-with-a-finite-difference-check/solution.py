import math


def path_derivative(grad_f, x, dx, y, dy, t):
    """[f_x * x'(t), f_y * y'(t), their sum] at the point (x(t), y(t)), each rounded to 4 decimals."""
    f_x, f_y = grad_f(x(t), y(t))
    term_x = f_x * dx(t)
    term_y = f_y * dy(t)
    return [round(term_x, 4), round(term_y, 4), round(term_x + term_y, 4)]


def numeric_path_derivative(f, x, y, t, h=1e-5):
    """Centered finite difference of g(t) = f(x(t), y(t)), rounded to 4 decimals."""
    if h <= 0:
        raise ValueError("Step size h must be positive.")

    g_plus = f(x(t + h), y(t + h))
    g_minus = f(x(t - h), y(t - h))
    return round((g_plus - g_minus) / (2 * h), 4)


def chain_rule_check(f, grad_f, x, dx, y, dy, ts, h=1e-5, tol=1e-3):
    """(max_gap, passed): the largest |chain rule - finite difference| over ts, and whether it is <= tol."""
    if h <= 0:
        raise ValueError("Step size h must be positive.")
    if not ts:
        raise ValueError("ts cannot be empty.")

    max_gap = max(
        abs(path_derivative(grad_f, x, dx, y, dy, t)[2] - numeric_path_derivative(f, x, y, t, h=h))
        for t in ts
    )
    max_gap = round(max_gap, 4)
    return (max_gap, max_gap <= tol)
