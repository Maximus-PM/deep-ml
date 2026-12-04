def overlap(likes_a, likes_b):
    # likes_a, likes_b: what each person is into, e.g. ["chess", "jazz"]
    # return how much their interests overlap: 0 = nothing, 1 = identical
    return len(set(likes_a)&set(likes_b))/len(set(likes_a)|set(likes_b))