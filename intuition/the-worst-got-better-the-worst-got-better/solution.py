def expected_retest(first, second, score):
    # first: each student's score on test 1 (a list)
    # second: the same students' scores on test 2, in the same order (a list)
    # score: a test-1 score, e.g. 55
    # return the expected test-2 score of a student who scored that on test 1, e.g. 61.0
    n = len(first)
    mean_x = sum(first) / n
    mean_y = sum(second) / n

    numerator = sum((x - mean_x) * (y - mean_y) for x, y in zip(first, second))
    denominator = sum((x - mean_x) ** 2 for x in first)

    if denominator == 0:
        return float(mean_y)

    slope = numerator / denominator
    intercept = mean_y - slope * mean_x

    return float(slope * score + intercept)
