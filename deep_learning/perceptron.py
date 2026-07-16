# Learning rate controls how large the weight updates are during training.
# Too small → learning is very slow.
# Too large → training may become unstable or diverge.
# Epochs determine how many times the model sees the full dataset.
# Too few epochs → underfitting (model does not learn enough).
# Too many epochs → overfitting (model memorizes training data).


import numpy as np
class Perceptron:
    def __init__(self, input_size, output_size):
        self.weights = np.random.randn(input_size, output_size)
        self.bias = np.zeros((1, output_size))

    def forward(self, X):
        self.z = np.dot(X, self.weights) + self.bias
        return np.maximum(self.z, 0)

    def train(self, X, y, learning_rate=0.1):
        output = self.forward(X)
        # dL/dy_hat for MSE
        error = 2 * (output - y)
        # ReLU derivative
        d_relu = (self.z > 0).astype(float)
        # chain rule
        delta = error * d_relu
        # gradients
        d_w = (1 / X.shape[0]) * np.dot(X.T, delta)
        d_b = (1 / X.shape[0]) * np.sum(delta, axis=0, keepdims=True)
        # gradient descent
        self.weights -= learning_rate * d_w
        self.bias -= learning_rate * d_b
        # MSE loss
        return np.mean((output - y) ** 2)





X = np.array([[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]])
y = np.array([[0.0], [1.0], [1.0], [0.0]])

input_size = 2
output_size = 1
model = Perceptron(input_size, output_size)
epochs = 50
for epoch in range(epochs):
    loss = model.train(X, y, learning_rate=0.01)
predictions = model.forward(X)



import multiprocessing
import math

def train_batch(model, X_batch, y_batch, learning_rate):
    return model.train(X_batch, y_batch, learning_rate)

def train_model_in_parallel(model, X, y,
                            batch_size,
                            num_epochs=100,
                            learning_rate=0.001):
    num_batches = math.ceil(len(X) / batch_size)
    for epoch in range(num_epochs):
        processes = []
        for batch_num in range(num_batches):
            start_idx = batch_num * batch_size
            end_idx = (batch_num + 1) * batch_size
            X_batch = X[start_idx:end_idx]
            y_batch = y[start_idx:end_idx]

            p = multiprocessing.Process(
                target=train_batch,
                args=(model, X_batch, y_batch, learning_rate)
            )
            processes.append(p)
            p.start()

        for p in processes:
            p.join()