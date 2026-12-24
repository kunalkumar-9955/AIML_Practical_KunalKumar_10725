"""
Practical 16: Semantic Network and Forward Chaining.
Facts and rules are represented using Python sets and dictionaries.
Run: python Practical_16_Semantic_Network_Forward_Chaining.py
"""

def forward_chain(facts, rules):
    """Repeatedly apply rules until no new fact can be inferred."""
    known = set(facts)
    changed = True
    while changed:
        changed = False
        for premises, conclusion in rules:
            if premises.issubset(known) and conclusion not in known:
                known.add(conclusion)
                changed = True
                print(f"Inferred: {conclusion}")
    return known


if __name__ == "__main__":
    # Semantic network facts (subject, relation, object).
    facts = {
        ("sparrow", "is_a", "bird"),
        ("bird", "has", "wings"),
        ("bird", "can", "fly"),
    }
    print("Semantic network:")
    for fact in sorted(facts):
        print(fact)

    # Forward chaining rules use named propositions for clarity.
    initial = {"sparrow_is_bird"}
    rules = [
        ({"sparrow_is_bird"}, "sparrow_has_wings"),
        ({"sparrow_is_bird"}, "sparrow_can_fly"),
        ({"sparrow_can_fly"}, "sparrow_is_animal"),
    ]
    print("\\nForward chaining:")
    inferred = forward_chain(initial, rules)
    print("All known facts:", sorted(inferred))
