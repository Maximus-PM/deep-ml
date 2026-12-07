def keep(chances, share):
    # Pair each index with its probability and sort from highest to lowest
    ranked = sorted(enumerate(chances), key=lambda x: x[1], reverse=True)
    
    kept = []
    total = 0.0
    for idx, prob in ranked:
        kept.append(idx)
        total += prob
        if total >= share:
            break
            
    return kept
