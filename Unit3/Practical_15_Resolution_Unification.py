"""
Practical 15: First-order unification and propositional resolution.
This practical demonstrates a small, readable unifier and resolution refutation.
Run: python Practical_15_Resolution_Unification.py
"""

def unify(x, y, substitutions=None):
    """Unify two terms represented as strings or tuples."""
    if substitutions is None:
        substitutions = {}
    if x == y:
        return substitutions
    if isinstance(x, str) and x.startswith("?"):
        substitutions[x] = y
        return substitutions
    if isinstance(y, str) and y.startswith("?"):
        substitutions[y] = x
        return substitutions
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for left, right in zip(x, y):
            substitutions = unify(left, right, substitutions)
            if substitutions is None:
                return None
        return substitutions
    return None


def resolve(clause1, clause2):
    """Return resolvents formed by removing a complementary literal pair."""
    results = []
    for literal in clause1:
        complement = literal[1:] if literal.startswith("~") else "~" + literal
        if complement in clause2:
            resolvent = (set(clause1) - {literal}) | (set(clause2) - {complement})
            results.append(frozenset(resolvent))
    return results


def resolution_refutation(clauses, max_rounds=20):
    """Return True if the empty clause is derived."""
    known = set(frozenset(c) for c in clauses)
    for _ in range(max_rounds):
        current = list(known)
        new = set()
        for i in range(len(current)):
            for j in range(i + 1, len(current)):
                new.update(resolve(current[i], current[j]))
        if frozenset() in new:
            return True
        if new.issubset(known):
            return False
        known.update(new)
    return False


if __name__ == "__main__":
    # Unify likes(?Who, tea) with likes(riya, ?Drink).
    print("Unification:", unify(("likes", "?Who", "tea"),
                               ("likes", "riya", "?Drink")))

    # Knowledge: P -> Q, P. Negated goal: ~Q.
    # CNF clauses: (~P or Q), P, ~Q. Resolution derives the empty clause.
    clauses = [{"~P", "Q"}, {"P"}, {"~Q"}]
    print("Theorem proved by refutation:", resolution_refutation(clauses))
