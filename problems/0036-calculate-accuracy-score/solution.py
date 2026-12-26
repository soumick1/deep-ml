import numpy as np

def accuracy_score(y_true, y_pred):
    acc = y_true == y_pred

    return np.sum(acc)/len(acc)