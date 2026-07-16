
import numpy as np

# O(num of points) time, O(1) space
def js(pred1, pred2):
    tp = 0
    disagreements = 0

    for i in range(len(pred1)):
        if pred1[i] == 1 and pred2[i] == 1:
            tp += 1

        if pred1[i] != pred2[i]:
            disagreements += 1

    return tp / (tp + disagreements) if tp + disagreements > 0 else 1.0


def js_np(y_pred1, y_pred2):
    y_pred1 = np.array(y_pred1)
    y_pred2 = np.array(y_pred2)
    tp = np.sum((y_pred1 == 1) & (y_pred2 == 1))
    disagreements = np.sum((y_pred1 != y_pred2))
    return tp / (tp + disagreements) if tp + disagreements > 0 else 0.0

if __name__ == "__main__":
    pred1 = [1, 1, 0, 0, 1, 0]
    pred2 = [1, 0, 0, 1, 1, 0]
    print(js(pred1, pred2))
    # j = TP / (TP + FP + FN)
