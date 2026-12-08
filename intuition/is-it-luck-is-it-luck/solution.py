import math
def surprise(heads, flips):
    # heads: how many of the flips came up heads
    # flips: how many times the coin was flipped
    # return 1 if a fair coin would do this easily, near 0 if it's very surprising
    if flips == 0:
        return 1.0

    # Distance from the expected 50/50 split
    distance = abs(heads - flips / 2)

    # Sum probabilities of all outcomes at least as far from 50/50
    p_value = 0.0
    for k in range(flips + 1):
        if abs(k - flips / 2) >= distance:
            p_value += math.comb(flips, k) * (0.5**flips)

    return p_value

