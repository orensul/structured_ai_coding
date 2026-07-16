
# each of them size n

# time O(logn) space O(1)
def get_median(a, b):
    n = len(a)
    low, high = 0, n

    while low <= high:
        # take mid1 elements from a
        mid1 = (low + high) // 2
        # take mid2 elements from b
        mid2 = n - mid1

        # find elements to the left and right of partition in a
        l1 = float("-inf") if mid1 == 0 else a[mid1-1]
        r1 = float("inf") if mid1 == n else a[mid1]

        # find elements to the left and right of partition in b
        l2 = float("-inf") if mid2 == 0 else b[mid2-1]
        r2 = float("inf") if mid2 == n else b[mid2]

        # if it is a valid partition (all left elements <= all right elements)
        if l1 <= r2 and l2 <= r1:
            return (max(l1, l2) + min(r1, r2)) / 2.0

        if l1 > r2:
            high = mid1 - 1
        else:
            low = mid1 + 1

    return 0

def get_median_naive(a, b):
    merged = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1

    while i < len(a):
        merged.append(a[i])
        i += 1

    while j < len(b):
        merged.append(b[j])
        j += 1

    mid = len(merged) // 2
    if len(merged) % 2 == 1:
        return merged[mid]
    return (merged[mid-1] + merged[mid]) / 2.0

a = [1, 12, 15, 26, 38]
b = [2, 13, 17, 30, 45]


print(get_median(a, b))
print(get_median_naive(a, b))


