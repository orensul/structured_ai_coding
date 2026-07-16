import torch

# Question:
# You are given a matrix A n*n say a Tensor, and you must find its inverse
# You are not allowed to use built-in function from matrix inversion: you must use gradient descent

# Solution:
# parametrize matrix B and minimize the loss (AB - id(N))^2 and we optimize min (AB - id(N))^2




def inverse_matrix(A: torch.Tensor, n_iter: int = 1000, l_r: float = 0.1) -> torch.Tensor:
    B = torch.randn_like(A, requires_grad=True)
    loss_fn = torch.nn.MSELoss()
    optimizer = torch.optim.Adam([B], lr=l_r)
    for i in range(n_iter):
        optimizer.zero_grad()
        loss = loss_fn(A @ B, torch.eye(A.shape[0]))
        loss.backward()
        optimizer.step()
    return B


def test_inverse():
    A = torch.randn(3, 3)
    pred_B = inverse_matrix(A)
    ground_truth = torch.inverse(A)
    # Check that learned inverse is close to true inverse
    assert torch.allclose(pred_B, ground_truth)
    print("Test passed!")

test_inverse()

# is gradient descent guaranteed to converge to the global minimum?
# yes because the loss is quadratic, therefore convex

# failure modes: non-invertible matrices: what it will converge to in such cases?
# In the null space of the matrix, it will not move, in the column space it will converge to Moore-Penrose inverse

# How can we get it converge to Moore-Penrose inverse
# Add L2 regularization

# Will a randomly sampled matrix typically be invertible?
# A square matrix is non-invertible when det(A) = 0.
# The determinant measures how much the matrix scales area/volume.
# If det(A) = 0, the matrix collapses the space into a lower dimension
# (for example: a plane into a line), which happens when the rows/columns are linearly dependent.
# Since information is lost, the transformation cannot be reversed.