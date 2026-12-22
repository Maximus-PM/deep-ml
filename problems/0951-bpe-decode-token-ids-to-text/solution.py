def bpe_decode(ids, vocab):
    """
    Args:
        ids: list[int] - token IDs to decode
        vocab: dict[int, str] - mapping from token ID to token string
    Returns:
        str - the decoded text
    """
    st=([' '+vocab[id][1:] if 'G' in vocab[id] else vocab[id] for id in ids])
    return "".join(st)
    pass