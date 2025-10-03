import numpy as np
from game import PLAYER, AI

def evaluate_window(window, piece):
    score = 0
    opp_piece = PLAYER if piece == AI else AI

    
    if window.count(piece) == 4:
        score += 100
    elif window.count(piece) == 3 and window.count(0) == 1:
        score += 10
    elif window.count(piece) == 2 and window.count(0) == 2:
        score += 5

    
    if window.count(opp_piece) == 3 and window.count(0) == 1:
        score -= 80

    return score

def evaluate_board(board, piece):
    score = 0

    
    center_array = [int(i) for i in list(board[:, board.shape[1] // 2])]
    center_count = center_array.count(piece)
    score += center_count * 6

    
    for r in range(board.shape[0]):
        row_array = [int(i) for i in board[r, :]]
        for c in range(board.shape[1] - 3):
            window = row_array[c:c + 4]
            score += evaluate_window(window, piece)

    
    for c in range(board.shape[1]):
        col_array = [int(i) for i in board[:, c]]
        for r in range(board.shape[0] - 3):
            window = col_array[r:r + 4]
            score += evaluate_window(window, piece)

    
    for r in range(board.shape[0] - 3):
        for c in range(board.shape[1] - 3):
            window = [board[r + i][c + i] for i in range(4)]
            score += evaluate_window(window, piece)

    
    for r in range(3, board.shape[0]):
        for c in range(board.shape[1] - 3):
            window = [board[r - i][c + i] for i in range(4)]
            score += evaluate_window(window, piece)

    return score