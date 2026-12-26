import math
import numpy as np

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    def sigmoid(x):
        return 1 / (1 + np.exp(-x))
    z = np.array(features).dot(weights) + bias
    probabilities = list(sigmoid(z))
    mse = [(labels[i] - probabilities[i])**2 for i in range(len(labels))]
    mse = np.sum(mse) / len(mse)
    return probabilities, mse