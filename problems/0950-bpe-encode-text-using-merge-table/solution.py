def bpe_encode(text, token_to_id, merges):
    """
    Args:
        text: str - input string to encode
        token_to_id: dict[str, int] - mapping from base tokens (e.g., characters) to IDs
        merges: list[tuple[tuple[int, int], int]] or dict[tuple[int, int], int]
                - ordered merge rules mapping (id1, id2) -> new_id
    Returns:
        list[int] - encoded sequence of token IDs
    """
    # 1. Convert base units (characters) to initial token IDs
    ids = [token_to_id[ch] for ch in text]

    # Support both a list of ((id1, id2), new_id) tuples and an ordered dict
    merge_items = merges.items() if isinstance(merges, dict) else merges

    # 2. Apply each merge rule in training order
    for pair, new_id in merge_items:
        new_ids = []
        j = 0
        while j < len(ids):
            if j < len(ids) - 1 and (ids[j], ids[j + 1]) == pair:
                new_ids.append(new_id)
                j += 2
            else:
                new_ids.append(ids[j])
                j += 1
        ids = new_ids

    return ids
