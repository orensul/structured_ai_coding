

# Given a 2D matrix/image, build a prefix-sum matrix so you can query the sum of any rectangle in O(1) time.
# integral[i][j] = sum of all A[r][c] for r <= i and c <= j
# integral[i][j] = A[i][j] + integral[i-1][j] + integral[i][j-1] - integral[i-1][j-1]

# O(n*m) for build and O(1) for query
def build_integral_image(A):
    if not A or not A[0]:
        return []

    rows, cols = len(A), len(A[0])
    S = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            up = S[i-1][j] if i > 0 else 0
            left = S[i][j-1] if j > 0 else 0
            diag = S[i-1][j-1] if i > 0 and j > 0 else 0
            S[i][j] = A[i][j] + up + left - diag
    return S

# r1, c1 top left, and r2, c2 bottom right
# Rectangle sum from (r1, c1) to (r2, c2) inclusive:
# + overlap because top-left area got removed twice

def rect_sum(S, r1, c1, r2, c2):
    total = S[r2][c2]
    above = S[r1-1][c2] if r1 > 0 else 0
    left = S[r2][c1-1] if c1 > 0 else 0
    overlap = S[r1-1][c1-1] if r1 > 0 and c1 > 0 else 0
    return total - above - left + overlap

