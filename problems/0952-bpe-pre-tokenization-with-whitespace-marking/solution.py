def pre_tokenize(text: str, marker: str = 'G') -> list[str]:
    """Pre-tokenize text into BPE-style word tokens with whitespace marking.

    Args:
        text: input string
        marker: single-character ASCII marker used to indicate a word-initial space
    Returns:
        list[str]: ordered list of token strings
    """
    tokens: list[str] = []
    n = len(text)
    i = 0

    while i < n:
        ch = text[i]

        # 1. Each '\n' or '\r' is emitted as its own token
        if ch in ('\n', '\r'):
            tokens.append(ch)
            i += 1

        # 2. Run of k consecutive spaces
        elif ch == ' ':
            j = i
            while j < n and text[j] == ' ':
                j += 1
            k = j - i

            # Followed directly by a word: emit k - 1 spaces, absorb 1 into marker
            if j < n and text[j] not in (' ', '\n', '\r'):
                tokens.extend([' '] * (k - 1))
                end = j
                while end < n and text[end] not in (' ', '\n', '\r'):
                    end += 1
                tokens.append(marker + text[j:end])
                i = end
            # Followed by '\n', '\r', or end of text: emit all k spaces
            else:
                tokens.extend([' '] * k)
                i = j

        # 3. Word at the start of text or directly after '\n' / '\r' (no marker)
        else:
            end = i
            while end < n and text[end] not in (' ', '\n', '\r'):
                end += 1
            tokens.append(text[i:end])
            i = end

    return tokens
