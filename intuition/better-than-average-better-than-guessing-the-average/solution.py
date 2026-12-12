def fit_score(actual, predicted):
    # actual, predicted: one number per day
    # return 1 for perfect, 0 for no better than always guessing the average
    mean_actual = sum(actual) / len(actual)
    
    ss_res = sum((a - p) ** 2 for a, p in zip(actual, predicted))
    ss_tot = sum((a - mean_actual) ** 2 for a in actual)
    
    if ss_tot == 0:
        return 1.0 if ss_res == 0 else 0.0
        
    return 1 - (ss_res / ss_tot)

