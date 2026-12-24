"""
Practical 21: Uncertain reasoning with confidence factors.
A simple weighted combination is used for demonstration.
Run: python Practical_21_Uncertain_Reasoning.py
"""

def combine_confidences(values):
    """Combine independent positive confidence factors (0 to 1)."""
    combined = 0.0
    for confidence in values:
        if not 0 <= confidence <= 1:
            raise ValueError("Every confidence value must be between 0 and 1.")
        # Combine evidence without counting the already-covered portion twice.
        combined = combined + confidence * (1 - combined)
    return combined


if __name__ == "__main__":
    # Example evidence supporting the hypothesis 'rain'.
    evidence = [0.70, 0.60, 0.40]
    result = combine_confidences(evidence)
    print("Evidence confidence values:", evidence)
    print(f"Combined confidence: {result:.2%}")
