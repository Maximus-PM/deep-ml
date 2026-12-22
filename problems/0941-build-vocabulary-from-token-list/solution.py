def build_vocab(tokens: list) -> dict:
    """
    Create a vocabulary dictionary mapping unique sorted tokens to integer IDs.
    """
    # Get unique tokens and sort them alphabetically
    all_words = sorted(set(tokens))
    
    # Map each token to a unique integer ID
    vocab = {token: idx for idx, token in enumerate(all_words)}
    return vocab
