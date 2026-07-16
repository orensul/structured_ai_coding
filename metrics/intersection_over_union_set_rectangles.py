# iou of two rectangles is: ratio between the area of their intersection and the sum of their respective areas.
# iou between sets of rectangles (one set for queries, the other for target)
# (x1, y1, x2, y2) 0 <= x1 < x2 and 0 <= y1 < y2

# time and space O(N*M)

import numpy as np

def box_area(boxes):
    return (boxes[:, 2] - boxes[:, 0]) * (boxes[:, 3] - boxes[:, 1])

def box_inter_union(boxes1, boxes2):
    area1 = box_area(boxes1) # (N,)
    area2 = box_area(boxes2) # (M,)

    lt = np.maximum(boxes1[:, None, :2], boxes2[:, :2]) # (N, 1, 2) with (1, M, 2) which is (N, M, 2)
    rb = np.minimum(boxes1[:, None, 2:], boxes2[:, 2:]) # (N, 1, 2) with (1, M, 2) which is (N, M, 2)

    wh = np.clip(rb - lt, a_min=0, a_max=None) # (N, M, 2)
    inter = wh[:, :, 0] * wh[:, :, 1] # (N, M)

    # make area1 shape (N, 1) and area2 (1, M) so result (N, M)
    union = area1[:, None] + area2 - inter
    return inter, union

def box_iou(boxes1, boxes2):
    inter, union = box_inter_union(boxes1, boxes2)
    return inter / union

boxes1 = np.array([
    [1, 2, 5, 6],
    [0, 0, 3, 4],
])

boxes2 = np.array([
    [2, 3, 6, 7],
    [0, 0, 2, 2],
])

print(box_iou(boxes1, boxes2))