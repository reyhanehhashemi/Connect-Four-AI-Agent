"""
engine.py

AI Algorithms: Implement the following functions:

- minimax
- alpha_beta_pruning
- expectimax

Each function should evaluate board states using a heuristic (see utils.py)
and return the best column to play.
"""
import numpy as np
#from termios import TIOCPKT_DOSTOP

from utils import evaluate_board
from game import ConnectFourGame, PLAYER, AI
ROW_COUNT, COLUMN_COUNT = 6,6
def minimax(game, depth, maximizing_player):
    valid_locations = game.get_valid_locations()
    is_terminal = game.winning_move(AI) or game.winning_move(PLAYER) or len(valid_locations) == 0

    if depth == 0 or is_terminal:
        if is_terminal:
            if game.winning_move(AI):
                return None, float('inf')
            elif game.winning_move(PLAYER):
                return None, -float('inf')
            else:  
                return None, 0
        else:
            return None, evaluate_board(game.board, AI)

    if maximizing_player:
        best_score = -np.inf
        best_col = np.random.choice(valid_locations)
        for col in valid_locations:
            row = game.get_next_open_row(col)
            temp_game = ConnectFourGame(*game.board.shape)
            temp_game.board = game.board.copy()
            temp_game.drop_piece(row, col, AI)
            _, score = minimax(temp_game, depth - 1, False)
            if score > best_score:
                best_score = score
                best_col = col
        return best_col, best_score

    else:  
        best_score = np.inf
        best_col = np.random.choice(valid_locations)
        for col in valid_locations:
            row = game.get_next_open_row(col)
            temp_game = ConnectFourGame(*game.board.shape)
            temp_game.board = game.board.copy()
            temp_game.drop_piece(row, col, PLAYER)
            _, score = minimax(temp_game, depth-1, True)
            if score < best_score:
                best_score = score
                best_col = col
        return best_col, best_score

def alpha_beta_pruning(game, depth, alpha, beta, maximizing_player):
    valid_locations = game.get_valid_locations()
    is_terminal = game.winning_move(AI) or game.winning_move(PLAYER) or len(valid_locations) == 0

    if depth == 0 or is_terminal:
        if is_terminal:
            if game.winning_move(AI):
                return None, float('inf')
            elif game.winning_move(PLAYER):
                return None, -float('inf')
            else:
                return None, 0  
        else:
            return None, evaluate_board(game.board, AI)

    if maximizing_player:
        best_value = -np.inf
        best_col = np.random.choice(valid_locations)
        for col in valid_locations:
            row = game.get_next_open_row(col)
            temp_game = ConnectFourGame(*game.board.shape)
            temp_game.board = game.board.copy()
            temp_game.drop_piece(row, col, AI)
            _, new_score = alpha_beta_pruning(temp_game, depth - 1, alpha, beta, False)
            if new_score is not None and new_score > best_value:
                best_value = new_score
                best_col = col
            alpha = max(alpha, best_value)
            if alpha >= beta:
                break  
        return best_col, best_value

    else:
        best_value = np.inf
        best_col = np.random.choice(valid_locations)
        for col in valid_locations:
            row = game.get_next_open_row(col)
            temp_game = ConnectFourGame(*game.board.shape)
            temp_game.board = game.board.copy()
            temp_game.drop_piece(row, col, PLAYER)
            _, new_score = alpha_beta_pruning(temp_game, depth - 1, alpha, beta, True)
            if new_score is not None and new_score < best_value:
                best_value = new_score
                best_col = col
            beta = min(beta, best_value)
            if alpha >= beta:
                break  
        return best_col, best_value


def expectimax(game, depth, maximizing_player):
    valid_locations = game.get_valid_locations()
    is_terminal = game.winning_move(AI) or game.winning_move(PLAYER) or len(valid_locations) == 0

    if depth == 0 or is_terminal:
        if is_terminal:
            if game.winning_move(AI):
                return None, float('inf')
            elif game.winning_move(PLAYER):
                return None, -float('inf')
            else:  
                return None, 0
        else:
            return None, evaluate_board(game.board, AI)

    if maximizing_player:
        best_value = -np.inf
        best_col = np.random.choice(valid_locations)
        for col in valid_locations:
            row = game.get_next_open_row(col)
            temp_game = ConnectFourGame(*game.board.shape)
            temp_game.board = game.board.copy()
            temp_game.drop_piece(row, col, AI)
            _, value = expectimax(temp_game, depth - 1, False)
            if value > best_value:
                best_value = value
                best_col = col
        return best_col, best_value
    else:
        
        total_value = 0
        for col in valid_locations:
            row = game.get_next_open_row(col)
            temp_game = ConnectFourGame(*game.board.shape)
            temp_game.board = game.board.copy()
            temp_game.drop_piece(row, col, PLAYER)
            _, new_score = expectimax(temp_game, depth - 1, True)

           
            if new_score is None:
                new_score = 0

            total_value += new_score

        average_value = total_value / len(valid_locations)
        return None, average_value
