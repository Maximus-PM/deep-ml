import re

def encode(text: str, vocab: dict) -> list:
    # 1. Split text into tokens and delimiters
    tokens = re.split(r'([,.:;?_!"()\']|--|\s)', text)
    
    # 2. Strip whitespace and remove empty pieces FIRST
    tokens = [item.strip() for item in tokens if item.strip()]
    
    # 3. Map each token in order to its integer ID
    # (Optional: handle unknown words if "<|unk|>" is in vocab)
    if "<|unk|>" in vocab:
        ids = [vocab.get(token, vocab["<|unk|>"]) for token in tokens]
    else:
        ids = [vocab[token] for token in tokens]
        
    return ids


def decode(ids: list, vocab: dict) -> str:
    # 1. Invert the vocabulary dictionary: {id: token}
    id_to_token = {idx: token for token, idx in vocab.items()}
    
    # 2. Join tokens back together with spaces
    text = " ".join([id_to_token[idx] for idx in ids])
    
    # 3. Remove extra spaces before punctuation marks
    text = re.sub(r'\s+([,.:;?_!"()\'])', r'\1', text)
    return text
