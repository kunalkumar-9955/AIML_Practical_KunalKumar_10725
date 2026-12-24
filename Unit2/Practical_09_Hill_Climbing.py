"""
Practical 9: Hill Climbing for numerical optimization.
Goal: maximize f(x) = -(x - 3)^2 + 10, whose maximum is at x = 3.
Run: python Practical_09_Hill_Climbing.py
"""

def objective(x):
    """Return the value to maximize."""
    return -((x - 3) ** 2) + 10


def hill_climbing(start, step=0.1, max_iterations=1000):
    """Move to a better neighboring point until no improvement is possible."""
    current = start
    for iteration in range(max_iterations):
        # Check the immediate left and right neighbors.
        candidates = [current - step, current + step]
        best_neighbor = max(candidates, key=objective)

        # Stop when neither neighbor improves the current solution.
        if objective(best_neighbor) <= objective(current):
            return current, objective(current), iteration

        current = best_neighbor

    return current, objective(current), max_iterations


if __name__ == "__main__":
    start = float(input("Enter starting x value (e.g. 0): "))
    x, score, steps = hill_climbing(start)
    print(f"Best x found: {x:.2f}")
    print(f"Maximum objective value: {score:.4f}")
    print(f"Iterations: {steps}")
