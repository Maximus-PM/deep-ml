import numpy as np

def complete(a, b, c, vectors):
    # Target vector: vec(b) - vec(a) + vec(c)
    target = np.array(vectors[b]) - np.array(vectors[a]) + np.array(vectors[c])
    target_norm = np.linalg.norm(target)
    
    # Exclude input words a, b, and c
    candidates = [word for word in vectors if word not in (a, b, c)]
    
    def cosine_sim(word):
        vec = np.array(vectors[word])
        denom = target_norm * np.linalg.norm(vec)
        return np.dot(target, vec) / denom if denom != 0 else -1.0

    # Pick the candidate with the highest cosine similarity (closest angle)
    return max(candidates, key=cosine_sim)
