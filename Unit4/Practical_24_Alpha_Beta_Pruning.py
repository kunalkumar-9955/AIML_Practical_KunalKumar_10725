"""
Practical 24: Alpha-Beta Pruning compared with plain Minimax.
Uses a fixed game tree whose leaves are utility values.
Run: python Practical_24_Alpha_Beta_Pruning.py
"""

TREE = [
    [3, 5, 6],
    [9, 1, 2],
    [0, -1, 4],
    [7, 5, 8],
]


def minimax_tree(tree):
    """Evaluate all leaves and return root value and leaf visit count."""
    visits = 0
    def evaluate(node, maximizing):
        nonlocal visits
        if isinstance(node, (int, float)):
            visits += 1
            return node
        values = [evaluate(child, not maximizing) for child in node]
        return max(values) if maximizing else min(values)
    return evaluate(tree, True), visits


def alpha_beta(node, alpha=float("-inf"), beta=float("inf"), maximizing=True, counter=None):
    """Minimax with alpha-beta bounds; counter tracks evaluated leaves."""
    if counter is None:
        counter = [0]
    if isinstance(node, (int, float)):
        counter[0] += 1
        return node

    if maximizing:
        value = float("-inf")
        for child in node:
            value = max(value, alpha_beta(child, alpha, beta, False, counter))
            alpha = max(alpha, value)
            if alpha >= beta:
                break  # Remaining children cannot change the decision.
        return value
    else:
        value = float("inf")
        for child in node:
            value = min(value, alpha_beta(child, alpha, beta, True, counter))
            beta = min(beta, value)
            if beta <= alpha:
                break
        return value


if __name__ == "__main__":
    plain_value, plain_visits = minimax_tree(TREE)
    pruned_visits = [0]
    pruned_value = alpha_beta(TREE, counter=pruned_visits)
    print(f"Minimax root value: {plain_value}; leaves evaluated: {plain_visits}")
    print(f"Alpha-Beta root value: {pruned_value}; leaves evaluated: {pruned_visits[0]}")
