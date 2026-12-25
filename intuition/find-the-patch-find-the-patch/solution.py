import numpy as np


def match(window, template):
  w = window - np.mean(window)
  t = template - np.mean(template)
  denom = np.linalg.norm(w) * np.linalg.norm(t)
  if denom == 0:
    return 0.0
  return np.sum(w * t) / denom
