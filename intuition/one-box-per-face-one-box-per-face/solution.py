def keep(scores, overlap):
  n = len(scores)
  result = [False] * n
  kept_indices = []

  # Sort box indices from highest score to lowest score
  order = sorted(range(n), key=lambda i: scores[i], reverse=True)

  for i in order:
    # Check overlap ONLY against boxes we have already decided to keep
    if all(overlap[i][k] <= 0.5 for k in kept_indices):
      result[i] = True
      kept_indices.append(i)

  return result
