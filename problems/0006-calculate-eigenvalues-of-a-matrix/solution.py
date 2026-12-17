def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    a, b, c, d = matrix[0][0], matrix[0][1], matrix[1][0], matrix[1][1]
    m = (a+d)/2
    p = a*d - b*c
    lambda_1 = m + (m**2 - p)**0.5
    lambda_2 = m - (m**2 - p)**0.5
    eigenvalues = [lambda_1, lambda_2]
    return eigenvalues