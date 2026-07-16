
# 1. dense mult is O(n^3) time O(n^2) space

# 2. sparse mult is O(n*k^2) where k is the number of non-zeros in a row or column.

import numpy as np

def sparse_vec_prod(a, b):
    i = j = res = 0

    while i < len(a) and j < len(b):
        idx_a, val_a = a[i]
        idx_b, val_b = b[j]

        if idx_a == idx_b:
            res += val_a * val_b
            i += 1
            j += 1
        elif idx_a < idx_b:
            i += 1
        else:
            j += 1

    return res


def sparse_transpose(A):
    A_T = [[] for _ in range(len(A))]

    for i in range(len(A)):
        for j, val in A[i]:
            A_T[j].append([i, val])

    return A_T
def sparse_matrix_product(A, B):
    n = len(A)
    B_T = sparse_transpose(B)
    res = np.zeros((n, n))

    for i in range(n):
        for j in range(n):
            res[i, j] = sparse_vec_prod(A[i], B_T[j])

    return res


def sparsify(A):
    n = len(A)
    res = [[] for _ in range(n)]

    for i in range(n):
        for j, val in enumerate(A[i]):
            if val == 0:
                continue
            res[i].append((j, val))
    return res









A = [[1, 0, 0], [0, 0, 1], [1, 1, 0]]
B = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
A = sparsify(A)
B = sparsify(B)
print(sparse_matrix_product(A, B))
