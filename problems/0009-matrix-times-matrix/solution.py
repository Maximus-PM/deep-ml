def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    c=[]
    if len(a[0])==len(b):
        for i in range(len(a)):
            l=[]
            for j in range(len(a[0])):
                s=0
                for k in range(len(a[0])):
                    s+=a[i][k]*b[k][j]
                l.append(s)
            c.append(l)
    else:
        return -1
    return c