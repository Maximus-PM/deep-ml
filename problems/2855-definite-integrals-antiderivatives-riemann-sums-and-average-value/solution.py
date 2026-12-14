def poly_integral(coeffs, a, b):
    """(antiderivative coefficients with constant 0, F(b) - F(a)), both rounded to 4 decimals."""
    if not coeffs:
        raise ValueError("coeffs cannot be empty.")

    anti_coeffs = [0.0] + [round(c / (i + 1), 4) for i, c in enumerate(coeffs)]
    f_b = sum((c / (i + 1)) * (b ** (i + 1)) for i, c in enumerate(coeffs))
    f_a = sum((c / (i + 1)) * (a ** (i + 1)) for i, c in enumerate(coeffs))
    return (anti_coeffs, round(f_b - f_a, 4))


def riemann_sum(f, a, b, n, rule="left"):
    """Sum of n rectangle areas f(t_i) * dt on [a, b] with the 'left', 'midpoint' or 'right' rule."""
    if n <= 0:
        raise ValueError("n must be positive.")
    if a == b:
        raise ValueError("a and b cannot be equal.")
    if rule not in ("left", "midpoint", "right"):
        raise ValueError("rule must be 'left', 'midpoint', or 'right'.")

    dt = (b - a) / n
    offset = {"left": 0.0, "midpoint": 0.5, "right": 1.0}[rule]
    return sum(f(a + (i + offset) * dt) * dt for i in range(n))


def average_value(f, big_f, a, b, n):
    """(mean of f at n midpoints, (F(b) - F(a)) / (b - a)), both rounded to 4 decimals."""
    if n <= 0:
        raise ValueError("n must be positive.")
    if a == b:
        raise ValueError("a and b cannot be equal.")

    dt = (b - a) / n
    approx_mean = round(sum(f(a + (i + 0.5) * dt) for i in range(n)) / n, 4)
    exact_mean = round((big_f(b) - big_f(a)) / (b - a), 4)
    return (approx_mean, exact_mean)
