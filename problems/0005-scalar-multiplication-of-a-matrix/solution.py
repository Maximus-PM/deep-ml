def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    return [[scalar*i[j] for j in range(len(matrix))] for i in matrix]
    pass