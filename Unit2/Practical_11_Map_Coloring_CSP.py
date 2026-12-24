"""
Practical 11: Map Coloring as a Constraint Satisfaction Problem.
Each region is a variable, colors are its domain, and adjacent regions
must have different colors.
Run: python Practical_11_Map_Coloring_CSP.py
"""

REGIONS = ["A", "B", "C", "D"]
COLORS = ["Red", "Green", "Blue"]
NEIGHBORS = {
    "A": ["B", "C"],
    "B": ["A", "C", "D"],
    "C": ["A", "B", "D"],
    "D": ["B", "C"],
}


def is_consistent(region, color, assignment):
    """Check the color against already-colored neighboring regions."""
    return all(assignment.get(n) != color for n in NEIGHBORS[region])


def backtrack(assignment):
    """Assign colors recursively; return a solution or None."""
    if len(assignment) == len(REGIONS):
        return assignment

    # Choose the next unassigned region.
    region = next(r for r in REGIONS if r not in assignment)

    for color in COLORS:
        if is_consistent(region, color, assignment):
            assignment[region] = color
            result = backtrack(assignment)
            if result is not None:
                return result
            del assignment[region]  # Undo choice (backtracking).

    return None


if __name__ == "__main__":
    solution = backtrack({})
    if solution:
        for region in REGIONS:
            print(f"Region {region}: {solution[region]}")
    else:
        print("No valid coloring exists.")
