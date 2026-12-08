import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    cols = list(zip(*data))
    col_means = np.mean(cols, axis=1)
    col_std = np.std(cols, axis=1)
    col_min = np.min(cols, axis=1)
    col_max = np.max(cols, axis=1)
    scaled_data = data - col_means
    norm_data = data - col_min
    normalized_data = norm_data / (col_max - col_min)
    standardized_data = scaled_data / col_std
    return standardized_data, normalized_data