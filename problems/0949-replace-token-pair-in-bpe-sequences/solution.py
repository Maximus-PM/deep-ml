def replace_pair(sequences, pair, new_id):
    """
    Args:
        sequences: list[list[int]] - list of token ID sequences
        pair: tuple(int, int) - adjacent pair to replace
        new_id: int - replacement token ID
    Returns:
        list[list[int]] - updated sequences with non-overlapping pairs replaced
    """
    updated_sequences = []

    for seq in sequences:
        new_seq = []
        j = 0
        while j < len(seq):
            if j < len(seq) - 1 and (seq[j], seq[j + 1]) == pair:
                new_seq.append(new_id)
                j += 2
            else:
                new_seq.append(seq[j])
                j += 1
        updated_sequences.append(new_seq)

    return updated_sequences
