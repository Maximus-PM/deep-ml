import numpy as np
import math

def compute_partial_derivatives(func_name: str, point: tuple[float, ...]) -> tuple[float, ...]:
    if func_name == 'poly2d':
        x, y = point
        return (2 * x * y + y ** 2, x ** 2 + 2 * x * y)
    elif func_name == 'exp_sum':
        x, y = point
        val = math.exp(x + y)
        return (val, val)
    elif func_name == 'product_sin':
        x, y = point
        return (math.sin(y), x * math.cos(y))
    elif func_name == 'poly3d':
        x, y, z = point
        return (2 * x * y, x ** 2 + z ** 2, 2 * y * z)
    elif func_name == 'squared_error':
        x, y = point
        return (2 * (x - y), -2 * (x - y))
    else:
        raise ValueError(f"Unknown function name: {func_name}")
