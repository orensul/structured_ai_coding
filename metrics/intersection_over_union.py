



def iou(rect_a, rect_b):
    """
    rect = ((x1, y1), (x2, y2))
    (x1, y1) = top left
    (x2, y2) = bottom right
    x is bigger to the right, y is bigger downwards
    """
    (a_x1, a_y1), (a_x2, a_y2) = rect_a
    (b_x1, b_y1), (b_x2, b_y2) = rect_b

    intersection_width = max(0, min(a_x2, b_x2) - max(a_x1, b_x1))
    intersection_height = max(0, min(a_y2, b_y2) - max(a_y1, b_y1))
    intersection_area = intersection_width * intersection_height
    area_a = (a_x2 - a_x1) * (a_y2 - a_y1)
    area_b = (b_x2 - b_x1) * (b_y2 - b_y1)
    union_area = area_a + area_b - intersection_area
    if union_area == 0:
        return 0
    return intersection_area / union_area

rect_a = ((0, 0), (4, 4))
rect_b = ((2, 2), (6, 6))
print(iou(rect_a, rect_b))