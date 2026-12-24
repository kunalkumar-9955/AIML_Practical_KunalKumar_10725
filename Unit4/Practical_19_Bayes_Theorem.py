"""
Practical 19: Conditional and posterior probability using Bayes' theorem.
Example: a diagnostic test with given prevalence, sensitivity and specificity.
Run: python Practical_19_Bayes_Theorem.py
"""

def bayes_posterior(prevalence, sensitivity, specificity):
    """P(Disease | Positive) = P(Positive | Disease)P(Disease)/P(Positive)."""
    true_positive = sensitivity * prevalence
    false_positive = (1 - specificity) * (1 - prevalence)
    probability_positive = true_positive + false_positive
    if probability_positive == 0:
        raise ValueError("Positive-test probability is zero.")
    return true_positive / probability_positive


if __name__ == "__main__":
    # Values are illustrative, not medical guidance.
    prevalence = 0.01
    sensitivity = 0.95
    specificity = 0.90
    posterior = bayes_posterior(prevalence, sensitivity, specificity)
    print(f"Prior disease probability: {prevalence:.2%}")
    print(f"Probability of positive test: "
          f"{sensitivity*prevalence + (1-specificity)*(1-prevalence):.2%}")
    print(f"Posterior probability after positive test: {posterior:.2%}")
