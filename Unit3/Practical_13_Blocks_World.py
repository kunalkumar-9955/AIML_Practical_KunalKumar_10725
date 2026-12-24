"""
Practical 13: Blocks World state representation and validation.
A state is represented as a dictionary: block -> support (another block or 'table').
Run: python Practical_13_Blocks_World.py
"""

def validate_state(state):
    """Validate supports, uniqueness and absence of stacking cycles."""
    blocks = set(state)
    if any(support != "table" and support not in blocks for support in state.values()):
        return False, "A block is placed on an unknown block."

    # Every block can support at most one block in this simple Blocks World.
    supports = [s for s in state.values() if s != "table"]
    if len(supports) != len(set(supports)):
        return False, "A block has more than one block directly on it."

    # Follow each support chain; revisiting a block indicates a cycle.
    for block in blocks:
        visited = set()
        current = block
        while current != "table":
            if current in visited:
                return False, "A circular stacking configuration was found."
            visited.add(current)
            current = state[current]
    return True, "Valid Blocks World state."


if __name__ == "__main__":
    # A is on the table, B is on A, and C is on the table.
    example = {"A": "table", "B": "A", "C": "table"}
    valid, message = validate_state(example)
    print("State:", example)
    print(message)
