import math

def most_likely_coin(flips, coins):
    heads = flips.count(1)
    tails = len(flips) - heads

    def log_likelihood(p):
        if p == 0:
            return 0.0 if heads == 0 else float('-inf')
        if p == 1:
            return 0.0 if tails == 0 else float('-inf')
        return heads * math.log(p) + tails * math.log(1 - p)

    return max(range(len(coins)), key=lambda i: log_likelihood(coins[i]))
