import math

def entropy(labels):
    total = len(labels)
    if total == 0:
        return 0.0
    
    ent = 0.0
    for label in ("toxic", "safe"):
        p = labels.count(label) / total
        if p > 0:
            ent -= p * math.log2(p)
    return ent

def split_score(left, right):
    total = len(left) + len(right)
    if total == 0:
        return 0.0
    
    parent_entropy = entropy(left + right)
    weighted_child_entropy = (
        (len(left) / total) * entropy(left) +
        (len(right) / total) * entropy(right)
    )
    
    return parent_entropy - weighted_child_entropy
