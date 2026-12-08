def next_chances(counts):
    # counts[i]: how often letter i came after a "t" in training
    # letters, in order: a, e, h, i, o, u
    # return one chance per letter (with add-1 smoothing to avoid 0s)
    vocab_size = len(counts)
    total = sum(counts) + vocab_size
    return [(c + 1) / total for c in counts]
