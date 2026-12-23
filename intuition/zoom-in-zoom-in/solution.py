import numpy as np

def between(square, fx, fy):
    # 1. Interpolate horizontally across the top row and bottom row
    top = square[0, 0] + (square[0, 1] - square[0, 0]) * fx
    bottom = square[1, 0] + (square[1, 1] - square[1, 0]) * fx
    
    # 2. Interpolate vertically between the top and bottom results
    return top + (bottom - top) * fy

