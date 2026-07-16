
# O(nlogn) time O(n) space
import numpy as np
def average_precision1(y_true, y_scores):
    sorted_indices = np.argsort(y_scores)[::-1]
    y_true_sorted = np.array(y_true)[sorted_indices]
    num_pos = np.sum(y_true_sorted)
    if num_pos == 0:
        return 0.0

    tp = 0
    precision_sum = 0.0
    for i, label in enumerate(y_true_sorted):
        if label == 1:
            tp += 1
            precision_at_i = tp / (i+1)
            precision_sum += precision_at_i
    return precision_sum / num_pos


def average_precision2(y_true, y_scores):
    sorted_indices = np.argsort(y_scores)[::-1]
    y_true_sorted = np.array(y_true)[sorted_indices]
    num_pos = np.sum(y_true_sorted)
    if num_pos == 0:
        return 0.0

    # tp_cumsum[i] = number of tp up to index i
    tp_cumsum = np.cumsum(y_true_sorted)
    ranks = np.arange(1, len(y_true_sorted) + 1)
    precision = tp_cumsum / ranks
    precision_at_positives = precision[y_true_sorted == 1]
    return np.sum(precision_at_positives) / num_pos

y_true = [0, 1, 1, 0, 1]
y_scores = [0.1, 0.4, 0.35, 0.8, 0.7]
ap = average_precision2(y_true, y_scores) # 0.6389
print(ap)

