import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    avg_list = [np.mean(ele) for ele in vectors]
    centered_vectors = []
    counter = 0
    for vector in vectors:
        centered_vector = []
        for ele in vector:
            ele -= avg_list[counter]
            centered_vector.append(ele)
        counter += 1
        centered_vectors.append(centered_vector)

    def cov(a,b):
        multiplied_vectors = []
        for i in range(len(a)):
            multiplied_vectors.append(a[i] * b[i])
        return float(np.sum(multiplied_vectors) / (len(multiplied_vectors) - 1))

    cov_matrix = [[0.0] * len(centered_vectors) for _ in range(len(centered_vectors))]

    for i in range(len(centered_vectors)):
        for j in range(len(centered_vectors)):
            cov_matrix[i][j] = cov(centered_vectors[i], centered_vectors[j])

    return cov_matrix