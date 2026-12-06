import numpy as np

def product_rule_derivative(f_coeffs: list, g_coeffs: list) -> list:
    if not f_coeffs or not g_coeffs:
        return [0.0]

    f = np.array(f_coeffs, dtype=float)
    g = np.array(g_coeffs, dtype=float)

    # 1. Derivatives f' and g'
    df = f[1:] * np.arange(1, len(f)) if len(f) > 1 else np.array([0.0])
    dg = g[1:] * np.arange(1, len(g)) if len(g) > 1 else np.array([0.0])

    # 2. Expand f'*g and f*g'
    term1 = np.convolve(df, g)
    term2 = np.convolve(f, dg)

    # 3. Pad to equal length and add
    max_len = max(len(term1), len(term2))
    term1 = np.pad(term1, (0, max_len - len(term1)))
    term2 = np.pad(term2, (0, max_len - len(term2)))
    result = np.round(term1 + term2, 4)

    # 4. Trim trailing zeros ('b' = back) and keep [0.0] if empty
    trimmed = np.trim_zeros(result, 'b')
    return [float(c) for c in trimmed] if len(trimmed) > 0 else [0.0]

# Example with trailing zeros (e.g., constant polynomials):
print(product_rule_derivative([5], [3]))        # Output: [0.0]
print(product_rule_derivative([1, 2], [3, 4]))  # Output: [10.0, 16.0]
