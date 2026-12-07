import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    if mode == 'row':
        return [float(np.mean(a)) for a in matrix]
    means = []
    col_sum = 0
    for i in range(len(matrix[0])):
        for j in range(len(matrix)):
            col_sum += matrix[j][i]
        col_mean = col_sum / len(matrix)
        col_sum = 0
        means.append(col_mean)
    return means