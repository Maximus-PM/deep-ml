def merge_once(tokens):
    if len(tokens) < 2:
        return list(tokens)

    # Helper to count non-overlapping left-to-right fits for a pair
    def non_overlapping_count(pair):
        count = 0
        i = 0
        while i < len(tokens) - 1:
            if (tokens[i], tokens[i + 1]) == pair:
                count += 1
                i += 2  # Skip the second token so it isn't reused
            else:
                i += 1
        return count

    # Find unique candidate pairs in order of appearance and pick the best
    unique_pairs = list(dict.fromkeys(zip(tokens, tokens[1:])))
    best_pair = max(unique_pairs, key=non_overlapping_count)
    merged_symbol = best_pair[0] + best_pair[1]

    # Perform the left-to-right merge
    new_tokens = []
    i = 0
    while i < len(tokens):
        if i < len(tokens) - 1 and (tokens[i], tokens[i + 1]) == best_pair:
            new_tokens.append(merged_symbol)
            i += 2
        else:
            new_tokens.append(tokens[i])
            i += 1

    return new_tokens
