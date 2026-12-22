def most_frequent_pair(sequences):
    """
    Args:
        sequences: list[list[int]] - list of token ID sequences
    Returns:
        tuple(int, int) or None - the most frequent adjacent pair, with ties
        broken by first appearance. Returns None if no pair exists.
    """
    counts = {}
    best_pair = None
    max_count = 0

    for seq in sequences:
        for j in range(len(seq) - 1):
            pair = (seq[j], seq[j + 1])
            counts[pair] = counts.get(pair, 0) + 1
            
            if counts[pair] > max_count:
                max_count = counts[pair]
                best_pair = pair

    return best_pair
