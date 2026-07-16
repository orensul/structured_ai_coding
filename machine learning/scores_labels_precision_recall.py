

# Given two arrays: scores and labels, compute precision and recall

# Clarification questions:
# 1. Is it single class or multi-class?
# 2. Are the scores normalized?

# Can you extend this to compute accuracy?
# Can you extend this for multi-class setup for precision?
import numpy as np

def compute_precision_recall_accuracy(probabilities, labels, threshold=0.5):
    if len(probabilities) != len(labels):
        return None
    predicted_labels = probabilities >= threshold
    tp = np.sum((predicted_labels == 1) & (labels == 1))
    fp = np.sum((predicted_labels == 1) & (labels == 0))
    fn = np.sum((predicted_labels == 0) & (labels == 1))
    tn = np.sum((predicted_labels == 0) & (labels == 0))

    precision = tp / (tp + fp) if tp+fp > 0 else 0.0
    recall = tp / (tp + fn) if tp+fn > 0 else 0.0
    accuracy = (tp + tn) / (tp + tn + fp + fn) if tp + tn + fp + fn > 0 else 0.0
    return precision, recall, accuracy



def multiclass_precision(probabilities, y_true):
    # choose class with highest probability
    y_pred = np.argmax(probabilities, axis=1)
    num_classes = probabilities.shape[1]
    precisions = {}

    for c in range(num_classes):
        tp = np.sum((y_pred == c) & (y_true == c))
        fp = np.sum((y_pred == c) & (y_true != c))
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        precisions[c] = precision

    return precisions



if __name__ == "__main__":
    # Binary test
    probabilities = np.array([0.9, 0.7, 0.6, 0.1])
    labels = np.array([1, 0, 0, 1])

    precision, recall, accuracy = compute_precision_recall_accuracy(
        probabilities,
        labels
    )

    print("Binary classification")
    print("Precision:", precision)
    print("Recall:", recall)
    print("Accuracy:", accuracy)
    print()

    probabilities = np.array([
        [0.7, 0.2, 0.1],
        [0.1, 0.8, 0.1],
        [0.2, 0.3, 0.5],
        [0.6, 0.3, 0.1]
    ])

    y_true = np.array([0, 1, 2, 1])

    precisions = multiclass_precision(probabilities, y_true)

    print(precisions)



