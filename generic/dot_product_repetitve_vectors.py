
from typing import List, Tuple

# encoding time O(n)
# dot product time O(k1+k2) space O(k1+k2) where k1, k2 are the number of compressed runs.
def encode_vector(arr):
    if not arr:
        return []
    curr_val = arr[0]
    res = []
    count = 1

    for x in arr[1:]:
        if x == curr_val:
            count += 1
        else:
            res.append((curr_val, count))
            count = 1
            curr_val = x
    res.append((curr_val, count))
    return res



def dot_product(v1, v2):
    i = j = result = 0

    while i < len(v1) and j < len(v2):
        val1, freq1 = v1[i]
        val2, freq2 = v2[j]
        common_freq = min(freq1, freq2)

        result += val1 * val2 * common_freq

        freq1 -= common_freq
        freq2 -= common_freq

        if freq1 == 0:
            i += 1
        else:
            v1[i] = (val1, freq1)

        if freq2 == 0:
            j += 1
        else:
            v2[j] = (val2, freq2)

    if i < len(v1) or j < len(v2):
        raise ValueError("Vectors have different lengths")
    return result


a = [1, 1, 1, 6, 6, 6, 3, 3, 3, 2, 2, 1]
b = [1, 1, 1, 8, 8, 8, 7, 6, 5]

a_encoded = encode_vector(a)
b_encoded = encode_vector(b)

print(a_encoded)
print(b_encoded)

print(dot_product(a_encoded, b_encoded))

