def update(opinions, friends):
    # opinions: one number per person
    # friends: friends[i] lists the positions of person i's friends
    # return everyone's new opinion after hearing their friends (your own counts as one voice too)
    return [(sum([opinions[i] for i in friends[j]])+opinions[j])/(len(friends[j])+1) for j in range(len(friends))]
    pass
