import math


def main_direction(points):
  n = len(points)
  mx = sum(x for x, _ in points) / n
  my = sum(y for _, y in points) / n

  s = [0.0, 0.0, 0.0]
  for x, y in points:
    dx, dy = x - mx, y - my
    s[0] += dx**2
    s[1] += dy**2
    s[2] += dx * dy

  theta = math.atan2(2 * s[2], s[0] - s[1]) / 2
  return [math.cos(theta), math.sin(theta)]
