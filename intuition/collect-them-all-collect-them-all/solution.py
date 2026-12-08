def expected_boxes(toys, have):
    return sum(toys / k for k in range(1, toys - have + 1))

