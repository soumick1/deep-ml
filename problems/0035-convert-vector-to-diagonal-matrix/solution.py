import numpy as np

def make_diagonal(x):
    diag = []
    for i in range(len(x)):
        diag.append([0]*len(x))
    for i in range(len(x)):
        diag[i][i] = x[i]
    return diag