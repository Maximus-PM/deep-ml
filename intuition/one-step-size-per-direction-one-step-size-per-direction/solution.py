import math

def steps(slopes_seen, step_size):
    result = []
    for history in slopes_seen:
        if not history:
            result.append(0.0)
            continue

        n = len(history)
        mean = sum(history) / n
        rms = math.sqrt(sum(g * g for g in history) / n)

        if rms == 0:
            result.append(0.0)
        else:
            result.append(-step_size * (mean / rms))

    return result
