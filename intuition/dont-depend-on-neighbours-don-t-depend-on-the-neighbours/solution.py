def normalize(batch, eps=1e-5):
    result = []
    for example in batch:
        mean = sum(example) / len(example)
        std = (sum((x - mean) ** 2 for x in example) / len(example) + eps) ** 0.5
        result.append([(x - mean) / std for x in example])
    return result
