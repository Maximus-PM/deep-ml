def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if(mode=='row'):
        return [sum(i)/len(matrix[0]) for i in matrix]
    else:
        return [sum(j)/len(matrix) for j in zip(*matrix)]