def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    m=pow(point[0]-known_points[0][0],2)+pow(point[1]-known_points[0][1],2)
    mi=0
    for i in range(len(known_points)):
        d=pow(point[0]-known_points[i][0],2)+pow(point[1]-known_points[i][1],2)
        if(d<m):
            m=d
            mi=i
    return labels[mi]