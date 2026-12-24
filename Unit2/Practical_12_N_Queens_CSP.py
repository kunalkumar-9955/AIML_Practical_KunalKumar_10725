"""
Practical 12: N-Queens using backtracking.
No two queens may share a column or diagonal.
Run: python Practical_12_N_Queens_CSP.py
"""

def solve_n_queens(n):
    board = []  # board[row] stores the chosen column for that row.
    solutions = []

    def safe(row, col):
        for previous_row, previous_col in enumerate(board):
            # Same column or same diagonal means the placement is unsafe.
            if previous_col == col or abs(previous_col - col) == abs(previous_row - row):
                return False
        return True

    def place_queen(row):
        if row == n:
            solutions.append(board.copy())
            return

        for col in range(n):
            if safe(row, col):
                board.append(col)
                place_queen(row + 1)
                board.pop()  # Remove the queen before trying another column.

    place_queen(0)
    return solutions


def display(solution):
    """Print a solution using Q for queen and . for an empty cell."""
    n = len(solution)
    for queen_col in solution:
        print(" ".join("Q" if col == queen_col else "." for col in range(n)))
    print()


if __name__ == "__main__":
    n = int(input("Enter board size N (4 or greater): "))
    if n < 1:
        print("N must be a positive integer.")
    else:
        solutions = solve_n_queens(n)
        print(f"Number of solutions for N={n}: {len(solutions)}")
        if solutions:
            print("First solution:")
            display(solutions[0])
