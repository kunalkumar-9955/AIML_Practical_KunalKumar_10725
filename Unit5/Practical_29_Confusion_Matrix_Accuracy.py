"""
Practical 29: Calculate accuracy from TP, TN, FP and FN.
Run: python Practical_29_Confusion_Matrix_Accuracy.py
"""

def calculate_accuracy(tp, tn, fp, fn):
    """Accuracy = (TP + TN) / (TP + TN + FP + FN)."""
    values = (tp, tn, fp, fn)
    if any(value < 0 for value in values):
        raise ValueError("Confusion matrix values cannot be negative.")
    total = sum(values)
    if total == 0:
        raise ValueError("Total observations must be greater than zero.")
    return (tp + tn) / total


if __name__ == "__main__":
    tp = int(input("True Positive (TP): "))
    tn = int(input("True Negative (TN): "))
    fp = int(input("False Positive (FP): "))
    fn = int(input("False Negative (FN): "))
    accuracy = calculate_accuracy(tp, tn, fp, fn)
    print(f"Accuracy: {accuracy:.4f} ({accuracy:.2%})")
