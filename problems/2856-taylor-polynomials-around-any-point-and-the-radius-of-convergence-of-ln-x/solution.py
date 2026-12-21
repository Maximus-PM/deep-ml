import math


def taylor_value(derivs, a, x):
    """Taylor polynomial around a built from derivs = [f(a), f'(a), f''(a), ...], evaluated at x, rounded to 4 decimals."""
    if not derivs:
        raise ValueError("derivs must not be empty")
    total = sum(
        derivs[i] / math.factorial(i) * ((x - a) ** i)
        for i in range(len(derivs))
    )
    return round(total, 4)


def ln_derivatives(n_terms):
    """[f(1), f'(1), ..., f^(n_terms - 1)(1)] for f = ln, as Python ints."""
    if n_terms <= 0:
        raise ValueError("n_terms must be positive")
    
    derivs = [0]
    for k in range(1, n_terms):
        val = ((-1) ** (k - 1)) * math.factorial(k - 1)
        derivs.append(val)
    return derivs


def ln_partial_sums(x, n_terms):
    """Partial sums S_1, ..., S_n_terms of the ln(x) series around 1, each rounded to 4 decimals."""
    if n_terms <= 0:
        raise ValueError("n_terms must be positive")
    if x <= 0 :
        raise ValueError("x must be in the interval of convergence (0, 2]")
    
    derivs = ln_derivatives(n_terms + 1)
    return [taylor_value(derivs[:k], 1, x) for k in range(2, n_terms + 2)]
