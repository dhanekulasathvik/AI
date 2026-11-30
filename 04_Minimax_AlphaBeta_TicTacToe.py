# Practical 4: Game-playing agent using Minimax and Alpha-Beta pruning.
# Tic-Tac-Toe: X is the maximizing player and O is the minimizing player.

EMPTY = " "
INITIAL_BOARD = ["X", EMPTY, EMPTY,
                 EMPTY, "O", EMPTY,
                 EMPTY, EMPTY, EMPTY]
WIN_LINES = [(0,1,2), (3,4,5), (6,7,8),
             (0,3,6), (1,4,7), (2,5,8),
             (0,4,8), (2,4,6)]

def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return "DRAW" if EMPTY not in board else None

def minimax(board, maximizing, stats):
    stats[0] += 1
    result = winner(board)
    if result == "X": return 1
    if result == "O": return -1
    if result == "DRAW": return 0

    best = -2 if maximizing else 2
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = "X" if maximizing else "O"
            score = minimax(board, not maximizing, stats)
            board[i] = EMPTY
            best = max(best, score) if maximizing else min(best, score)
    return best

def alpha_beta(board, maximizing, alpha, beta, stats):
    stats[0] += 1
    result = winner(board)
    if result == "X": return 1
    if result == "O": return -1
    if result == "DRAW": return 0

    if maximizing:
        value = -2
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = "X"
                value = max(value, alpha_beta(board, False, alpha, beta, stats))
                board[i] = EMPTY
                alpha = max(alpha, value)
                if alpha >= beta:
                    stats[1] += 1
                    break
        return value
    else:
        value = 2
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = "O"
                value = min(value, alpha_beta(board, True, alpha, beta, stats))
                board[i] = EMPTY
                beta = min(beta, value)
                if alpha >= beta:
                    stats[1] += 1
                    break
        return value

def find_best_move(board, use_pruning):
    board = list(board)
    stats = [0, 0]  # visited nodes, cut-offs
    best_score, best_move = -2, None
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = "X"
            score = (alpha_beta(board, False, -2, 2, stats) if use_pruning
                     else minimax(board, False, stats))
            board[i] = EMPTY
            if score > best_score:
                best_score, best_move = score, i
    return best_move, best_score, stats

if __name__ == "__main__":
    print("Initial board:")
    for row in range(3):
        print(" | ".join(x if x != EMPTY else "." for x in INITIAL_BOARD[row*3:row*3+3]))
    move, score, stats = find_best_move(INITIAL_BOARD, False)
    print("Minimax: best square =", move + 1, "score =", score,
          "nodes =", stats[0])
    move, score, stats = find_best_move(INITIAL_BOARD, True)
    print("Alpha-Beta: best square =", move + 1, "score =", score,
          "nodes =", stats[0], "cut-offs =", stats[1])
