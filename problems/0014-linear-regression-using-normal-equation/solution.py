import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    theta_1 = np.linalg.inv(np.matmul(np.transpose(X), np.array(X)))
    theta = np.matmul(np.matmul(theta_1, np.transpose(X)), np.array(y))
    return theta