"""
Practical 23: Tic-Tac-Toe AI using Minimax.
The human plays X and the computer plays O.
Run: python Practical_23_Tic_Tac_Toe_Minimax.py
"""

def winner(board):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a, b, c in lines:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def minimax(board, maximizing):
    """Return score from O's perspective."""
    result = winner(board)
    if result == "O":
        return 1
    if result == "X":
        return -1
    if " " not in board:
        return 0

    if maximizing:
        best = -float("inf")
        for i, cell in enumerate(board):
            if cell == " ":
                board[i] = "O"
                best = max(best, minimax(board, False))
                board[i] = " "
        return best

    best = float("inf")
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "X"
            best = min(best, minimax(board, True))
            board[i] = " "
    return best


def best_move(board):
    best_score, move = -float("inf"), None
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move


def show(board):
    for row in range(3):
        print(" | ".join(board[row*3:row*3+3]))
        if row < 2:
            print("--+---+--")


if __name__ == "__main__":
    board = [" "] * 9
    print("Positions are numbered 1 to 9, left to right.")
    while not winner(board) and " " in board:
        show(board)
        try:
            move = int(input("Your move (1-9): ")) - 1
            if move not in range(9) or board[move] != " ":
                print("Choose an empty position from 1 to 9.")
                continue
        except ValueError:
            print("Enter a number.")
            continue
        board[move] = "X"
        if winner(board) or " " not in board:
            break
        computer_move = best_move(board)
        board[computer_move] = "O"
        print(f"Computer chose {computer_move + 1}.")
    show(board)
    print("Result:", winner(board) or "Draw")
