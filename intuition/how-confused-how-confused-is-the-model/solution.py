import numpy as np


def perplexity(chances):
  # chances: the chance the model gave each actual next word
  # return how confused it was, as "like choosing among k words"
  chances = np.asarray(chances, dtype=float)
  if chances.size == 0:
    return 1.0
  if np.any(chances <= 0):
    return float("inf")

  avg_penalty = -np.mean(np.log(chances))
  return float(np.exp(avg_penalty))
