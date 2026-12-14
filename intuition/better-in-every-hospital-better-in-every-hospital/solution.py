def treatment_effect(hospitals):
    # hospitals: one row per hospital, [treated_recovered, treated_total, untreated_recovered, untreated_total]
    # return how much the treatment changes the recovery rate, e.g. 0.1 for 10 points better, -0.1 for worse
    weighted_diff_sum = 0.0
    grand_total = 0
    
    for treated_rec, treated_tot, untreated_rec, untreated_tot in hospitals:
        hospital_total = treated_tot + untreated_tot
        if hospital_total == 0:
            continue
            
        treated_rate = treated_rec / treated_tot
        untreated_rate = untreated_rec / untreated_tot
        
        weighted_diff_sum += (treated_rate - untreated_rate) * hospital_total
        grand_total += hospital_total
        
    return weighted_diff_sum / grand_total if grand_total > 0 else 0.0
