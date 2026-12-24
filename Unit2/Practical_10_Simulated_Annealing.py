"""
Practical 10: Simulated Annealing optimization.
It sometimes accepts a worse move, helping it escape local optima.
Run: python Practical_10_Simulated_Annealing.py
"""

import math
import random


def objective(x):
    """A multimodal function with several local maxima."""
    return math.sin(5 * x) * (1 - math.tanh(x * x / 10)) + 0.5 * math.cos(2 * x)


def simulated_annealing(start, initial_temp=10.0, cooling=0.995,
                        min_temp=1e-4, step_size=0.25):
    current = start
    current_score = objective(current)
    best, best_score = current, current_score
    temperature = initial_temp
    iterations = 0

    while temperature > min_temp:
        candidate = current + random.uniform(-step_size, step_size)
        candidate_score = objective(candidate)
        change = candidate_score - current_score

        # Always accept an improvement. Sometimes accept a worse move.
        if change > 0 or random.random() < math.exp(change / temperature):
            current, current_score = candidate, candidate_score

        if current_score > best_score:
            best, best_score = current, current_score

        temperature *= cooling
        iterations += 1

    return best, best_score, iterations


if __name__ == "__main__":
    random.seed(42)  # Makes the demonstration reproducible.
    start = float(input("Enter starting x value (e.g. 0): "))
    x, score, steps = simulated_annealing(start)
    print(f"Best x found: {x:.4f}")
    print(f"Objective value: {score:.4f}")
    print(f"Iterations: {steps}")
