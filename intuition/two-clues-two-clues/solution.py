import math

def combine(base_chance, clue_chances):
    # Convert base probability to prior odds
    base_odds = base_chance / (1 - base_chance)
    
    # Each clue's Bayes factor = posterior_odds / prior_odds
    bayes_factors = [
        (p / (1 - p)) / base_odds 
        for p in clue_chances
    ]
    
    # Posterior odds = prior_odds * product of all Bayes factors
    final_odds = base_odds * math.prod(bayes_factors)
    
    # Convert odds back to probability
    return final_odds / (1 + final_odds)
