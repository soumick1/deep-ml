import numpy as np
def train_neuron(features: np.ndarray, labels: np.ndarray, initial_weights: np.ndarray, initial_bias: float, learning_rate: float, epochs: int) -> (np.ndarray, float, list[float]):
    # Your code here
    mse_values = []
    for e in range(epochs):
        z = np.array(features).dot(initial_weights) + initial_bias
        probabilities = 1/(1 + np.exp(-z))
        mse = np.sum((probabilities - labels)**2) / len(labels)
        dz = (probabilities - labels) * probabilities * (1 - probabilities) * 2 / len(labels)

        dw = np.transpose(features).dot(dz)
        db = np.sum(dz)
        updated_weights = initial_weights - learning_rate*dw
        updated_bias = initial_bias - learning_rate*db
        initial_weights, initial_bias = updated_weights, updated_bias
        mse_values.append(mse)
    return updated_weights, updated_bias, mse_values