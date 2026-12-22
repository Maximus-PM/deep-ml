import re

def tokenize_text(text: str) -> list:
    """
    Split raw text into tokens using regex-based splitting on whitespace
    and punctuation. Returns a list of non-empty stripped tokens.
    """
    # Wrap the pattern in () to keep the matched delimiters in the list
    tokens = re.split(r'([,.:;?_!"()\']|--|\s)', text)
    
    # 1. Strip whitespace from each piece
    # 2. Drop pieces that are empty after stripping
    return [item.strip() for item in tokens if item.strip()]
