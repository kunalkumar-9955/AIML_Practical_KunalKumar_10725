"""
Practical 30: Rule-based loan approval classifier and evaluation.
Creates a small labelled sample, predicts using a transparent rule, and
calculates precision, recall and F1-score without external libraries.
Run: python Practical_30_Loan_Approval_Classifier.py
"""

def predict_approval(income, credit_score, debt_ratio):
    """Simple educational rule; not suitable for real lending decisions."""
    return int(income >= 30000 and credit_score >= 650 and debt_ratio <= 0.4)


def metrics(actual, predicted):
    tp = sum(a == 1 and p == 1 for a, p in zip(actual, predicted))
    tn = sum(a == 0 and p == 0 for a, p in zip(actual, predicted))
    fp = sum(a == 0 and p == 1 for a, p in zip(actual, predicted))
    fn = sum(a == 1 and p == 0 for a, p in zip(actual, predicted))

    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return tp, tn, fp, fn, precision, recall, f1


if __name__ == "__main__":
    # Synthetic examples: (income, credit score, debt ratio), actual label.
    samples = [
        ((50000, 720, 0.20), 1),
        ((25000, 610, 0.55), 0),
        ((42000, 680, 0.30), 1),
        ((35000, 630, 0.25), 0),
        ((60000, 700, 0.45), 0),
        ((31000, 660, 0.35), 1),
    ]
    actual = [label for _, label in samples]
    predicted = [predict_approval(*features) for features, _ in samples]
    tp, tn, fp, fn, precision, recall, f1 = metrics(actual, predicted)
    print("Confusion matrix counts:")
    print(f"TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall:    {recall:.2%}")
    print(f"F1-score:  {f1:.2%}")
