def heat_illusion(heat, cold):
    """Firing records of the four neurons of the McCulloch-Pitts heat-illusion net."""
    a=[0]
    b=[0]
    cold_felt=[0]
    heat_felt=[0]
    cold.extend([0,0])
    heat.extend([0,0])
    for i in range(len(heat)):
        if(cold[i]):
            a.append(1)
        else:
            a.append(0)
        if(a[i]==1 and cold[i]!=1):
            b.append(1)
        else:
            b.append(0)
        if(cold[i]==1 and a[i]==1):
            cold_felt.append(1)
        else:
            cold_felt.append(0)
        if(heat[i]==1 or b[i]==1):
            heat_felt.append(1)
        else:
            heat_felt.append(0)
    return {"a":a,"b":b,"heat_felt":heat_felt,"cold_felt":cold_felt}
    pass
