def compress(change):
    rows, cols = len(change), len(change[0])
    
    for r in change:
        for j, val in enumerate(r):
            if val != 0:
                column = [change[i][j] / val for i in range(rows)]
                return [column, list(r)]
                
    return [[0.0] * rows, [0.0] * cols]
