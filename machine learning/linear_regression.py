
import numpy as np

# time: X_T_X O(n*d^2). X_T_X_inv O(d^3).
# memory O(n*d)

# Why least squares?
# Squared loss is differentiable and convex. It penalizes large errors strongly and gives a closed-form solution.

# Why it is convex?
# Quadratic functions with positive semidefinite Hessians (2*X_T_X) are convex.

# What if dataset is huge? one trillion points
# he normal equation becomes impractical because
# (1) the dataset may not fit in memory. (2) X_T_X requires multiple passes. (3) storing all points is expensive.
# In practice I would switch to minibatch SGD and stream data incrementally.

def least_square_fit(points):
    x = points[:, 0]
    y = points[:, 1]

    # Create a matrix X with columns [x, 1], The extra column models the intercept term b. Without it, the model would be forced through the origin.
    X = np.vstack([x, np.ones(len(x))]).T

    # closed form solution: X (n,2), X_T (2,n) y (n), X_T_X (2,2),  X_T_X_inv_X_T (2,n), X_T_X_inv_X_T_y (2,1)
    theta = np.linalg.inv(X.T @ X) @ X.T @ y
    m, b = theta
    return m, b



import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader

# training data
x = torch.tensor([[1.0],
                  [2.0],
                  [3.0],
                  [4.0]])

y = torch.tensor([[2.0],
                  [3.0],
                  [5.0],
                  [7.0]])

# dataset object
dataset = TensorDataset(x, y)
# minibatch loader
loader = DataLoader(dataset, batch_size=2, shuffle=True)
# linear regression model
model = nn.Linear(1, 1)
# mean squared error
criterion = nn.MSELoss()
# stochastic gradient descent
optimizer = optim.SGD(model.parameters(), lr=0.01)

# training loop
for epoch in range(100):
    for x_batch, y_batch in loader:
        optimizer.zero_grad()
        predictions = model(x_batch)
        loss = criterion(predictions, y_batch)
        loss.backward()
        optimizer.step()

# learned parameters
print(model.weight)
print(model.bias)



points = np.array([[1, 2], [2, 3], [3, 5], [4, 7]])
m, b = least_square_fit(points)
print(f"y = {m}x + {b}")