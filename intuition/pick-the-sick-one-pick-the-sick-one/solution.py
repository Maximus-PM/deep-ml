import numpy as np

def ranking_score(scores, sick):
    scores = np.asarray(scores)
    sick = np.asarray(sick)
    
    sick_scores = scores[sick == 1]
    healthy_scores = scores[sick == 0]
    
    # Compare every sick score (column) against every healthy score (row)
    wins = (sick_scores[:, None] > healthy_scores).sum()
    ties = (sick_scores[:, None] == healthy_scores).sum()
    
    total_pairs = len(sick_scores) * len(healthy_scores)
    return float((wins + 0.5 * ties) / total_pairs)

