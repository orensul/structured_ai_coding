def findLocalMin(arr):
    n = len(arr)

    if n == 0:
        return None

    if n == 1:
        return arr[0]

    if arr[0] <= arr[1]:
        return arr[0]

    if arr[-1] <= arr[-2]:
        return arr[-1]

    for i in range(1, n - 1):
        if arr[i] <= arr[i - 1] and arr[i] <= arr[i + 1]:
            return arr[i]

    return None


def findLocalMinBinSearch(arr):
    n = len(arr)

    if n == 0:
        return None

    if n == 1:
        return 0

    left = 0
    right = n - 1

    while left < right:
        mid = (left + right) // 2

        # If the right neighbor is smaller/equal, then moving right goes downhill.
        # Therefore, a local minimum is guaranteed somewhere in [mid + 1, right].
        if arr[mid] >= arr[mid + 1]:
            left = mid + 1

        # Otherwise arr[mid] < arr[mid + 1], so the right side is uphill.
        # If arr[mid] is also <= left neighbor, then arr[mid] is a local minimum.
        elif mid == 0 or arr[mid] <= arr[mid - 1]:
            return mid

        # Otherwise the left neighbor is smaller: arr[mid - 1] < arr[mid].
        # Moving left goes downhill, so a local minimum is guaranteed in [left, mid - 1].
        else:
            right = mid - 1

    return left