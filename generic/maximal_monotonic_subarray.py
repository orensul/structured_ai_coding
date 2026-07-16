

import numpy as np
def count_max_monotonic_mat_op(A):
    A = np.array(A)
    if len(A) == 0:
        return 0
    A = A[np.diff(A, append=np.nan) != 0]
    if len(A) <= 1:
        return 1

    # instead of directly searching for the longest monotonic subarray, we detect: increasing -> decreasing, decreasing -> increasing
    # Check A[i] -> A[i+1] and A[i+1] -> A[i+2]
    left_is_increasing = A[:-2] < A[1:-1] # A[i] < A[i+1]
    right_is_increasing = A[1:-1] < A[2:] # A[i+1] < A[i+2]
    has_direction_change = left_is_increasing != right_is_increasing
    number_of_direction_changes = int((has_direction_change.sum()))
    return 1 + number_of_direction_changes # convert comparisons to elements

A = [1, 2, 3, 2, 1, 5, 6]
r = count_max_monotonic_mat_op(A)
print(r)

def count_max_monotonic(A):
    n = len(A)
    if n <= 1:
        return n
    i = 1

    while i < n and A[i-1] == A[i]:
        i += 1

    if i == n:
        return 1

    direction = A[i] > A[i-1]
    count = 1

    for j in range(i+1, n):
        if A[j] == A[j-1]:
            continue
        new_direction = A[j] > A[j-1]
        if direction != new_direction:
            count += 1
            direction = new_direction

    return count

