import math
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    t1=(matrix[0][0]+matrix[1][1])
    t2=math.sqrt(t1**2-4*(matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]))/2
    eigenvalues=[t1/2+t2,t1/2-t2]
    return eigenvalues