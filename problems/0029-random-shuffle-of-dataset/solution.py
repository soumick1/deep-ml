import numpy as np

def shuffle_data(X, y, seed=None):
    # Your code here
    np.random.seed(seed)
    idx = np.random.permutation(len(X))
    X_shuffled = X[idx]
    y_shuffled = y[idx]
    return X_shuffled, y_shuffled