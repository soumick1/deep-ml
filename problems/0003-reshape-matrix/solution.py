import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    now_shape = [len(a), len(a[0])]
    if now_shape[0]*now_shape[1] != new_shape[0] * new_shape[1]:
        return []
    flattened_vector = []
    for a_vec in a:
        flattened_vector.extend(a_vec)
    reshaped_matrix = []
    buff = []
    for i in range(len(flattened_vector)):
        buff.append(flattened_vector[i])
        if len(buff) == new_shape[1]:
            reshaped_matrix.append(buff)
            buff = []
    return reshaped_matrix