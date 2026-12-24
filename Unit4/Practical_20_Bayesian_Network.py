"""
Practical 20: Small Burglary-Alarm Bayesian Network.
Computes a joint probability for a selected assignment by enumerating
Burglary, Earthquake, Alarm, JohnCalls and MaryCalls.
Run: python Practical_20_Bayesian_Network.py
"""

P_B = 0.001
P_E = 0.002

# P(Alarm=True | Burglary, Earthquake)
P_A = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001,
}


def probability(assignment):
    """Calculate joint probability for a complete Boolean assignment."""
    b, e, a, j, m = (assignment[k] for k in
                     ("B", "E", "A", "J", "M"))
    p_b = P_B if b else 1 - P_B
    p_e = P_E if e else 1 - P_E
    p_alarm = P_A[(b, e)]
    p_a = p_alarm if a else 1 - p_alarm
    p_j_true = 0.90 if a else 0.05
    p_m_true = 0.70 if a else 0.01
    p_j = p_j_true if j else 1 - p_j_true
    p_m = p_m_true if m else 1 - p_m_true
    return p_b * p_e * p_a * p_j * p_m


if __name__ == "__main__":
    case = {"B": True, "E": False, "A": True, "J": True, "M": False}
    print("Assignment:", case)
    print(f"Joint probability: {probability(case):.10f}")
