
# time O(h*w) space O(1)

# Follow up
# What if the matrix is too large to fit in memory?
# Process the matrix row by row from disk or a stream. So memory is O(width)

def is_toeplitz_stream(matrix):
    if not matrix or not matrix[0]:
        return True
    rows, cols = len(matrix), len(matrix[0])
    prev = None

    for row in rows:
        if prev:
            if row[1:] != prev[:-1]:
                return False
        prev = row
    return True

def is_toeplitz(matrix):
    if not matrix or not matrix[0]:
        return True
    rows, cols = len(matrix), len(matrix[0])

    for i in range(1, rows):
        for j in range(1, cols):
            if matrix[i-1][j-1] != matrix[i][j]:
                return False
    return True


# tests
print(is_toeplitz([
    [1, 2, 3],
    [4, 1, 2],
    [5, 4, 1]
]))  # True

print(is_toeplitz([
    [1, 2],
    [2, 2]
]))  # False
