import re

def tokenize(vocab, text, mode):
    """
    vocab: dict[str, int] containing '<|unk|>' and '<|endoftext|>'
    text: str (if mode='encode') or list[int] (if mode='decode')
    mode: 'encode' or 'decode'
    """
    if mode == 'encode':
        # 1. Split text on whitespace and punctuation while keeping delimiters
        tokens = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        
        # 2. Strip whitespace and filter out empty tokens
        tokens = [item.strip() for item in tokens if item.strip()]
        
        # 3. Map tokens to IDs, falling back to '<|unk|>' for unseen words
        unk_id = vocab['<|unk|>']
        return [vocab.get(token, unk_id) for token in tokens]

    elif mode == 'decode':
        # 1. Create reverse lookup dictionary {id: token}
        id_to_token = {idx: token for token, idx in vocab.items()}
        
        # 2. Convert IDs back to tokens and join with spaces
        decoded_text = " ".join([id_to_token[idx] for idx in text])
        
        # 3. Clean up spaces before punctuation marks
        decoded_text = re.sub(r'\s+([,.:;?_!"()\'])', r'\1', decoded_text)
        return decoded_text

    else:
        raise ValueError("mode must be 'encode' or 'decode'")
