import math

def position_tag(position, length):
    # position: where the word is (0 = the first word)
    # length: how many words the sentence has
    # return a list of numbers (at most 16) to add to that word
    d_model = 16
    tag = []
    for i in range(d_model):
        angle = position / (10000 ** ((2 * (i // 2)) / d_model))
        if i % 2 == 0:
            tag.append(math.sin(angle))
        else:
            tag.append(math.cos(angle))
    return tag

