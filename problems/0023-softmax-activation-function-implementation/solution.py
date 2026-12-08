import numpy as np

def softmax(scores: list[float]) -> list[float]:
    exponents = np.exp(scores - np.max(scores))
    return exponents / np.sum(exponents)