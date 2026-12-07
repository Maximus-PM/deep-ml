def pick(chances, roll):
    # chances: how often each outcome comes up, adding up to 1
    # roll: a fair random number, 0 <= roll < 1
    # return the outcome (an index) this roll gives
    cc=[]
    s=0
    for i in chances:
        s+=i
        cc.append(s)
    for i in cc:
        if(roll<i):
            return cc.index(i)
    pass
