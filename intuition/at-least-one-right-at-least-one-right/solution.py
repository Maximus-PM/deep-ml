import math

def pass_at_k(tries, correct, k):
    # tries: how many answers the model wrote (n)
    # correct: how many of them are right (c)
    # k: how many different answers you pick at random
    # return the chance at least one of your k is right
    
    # If there aren't enough wrong answers to fill all k picks, you must pick at least 1 right answer
    if tries - correct < k:
        return 1.0
        
    return 1.0 - math.comb(tries - correct, k) / math.comb(tries, k)

