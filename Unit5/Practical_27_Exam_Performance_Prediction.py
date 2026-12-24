"""
Practical 27: Predict examination outcome from attendance and internal marks.
This is a small illustrative rule-based predictor, not a validated academic model.
Run: python Practical_27_Exam_Performance_Prediction.py
"""

def predict_outcome(attendance, internal_marks):
    """Apply transparent example thresholds."""
    if not 0 <= attendance <= 100 or not 0 <= internal_marks <= 40:
        raise ValueError("Attendance must be 0-100 and internal marks 0-40.")
    if attendance >= 75 and internal_marks >= 28:
        return "Likely to perform well"
    if attendance >= 60 and internal_marks >= 20:
        return "Moderate performance expected"
    return "At-risk: additional support recommended"


if __name__ == "__main__":
    attendance = float(input("Attendance percentage (0-100): "))
    marks = float(input("Internal marks (0-40): "))
    print("Prediction:", predict_outcome(attendance, marks))
