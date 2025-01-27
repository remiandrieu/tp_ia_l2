"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.

    >>> board1 = [[EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY]]
    >>> player(board1)
    'X'
    >>> board2 = [[X, EMPTY, X], [EMPTY, O, O], [EMPTY, EMPTY, EMPTY]]
    >>> player(board2)
    'X'
    >>> board3 = [[X, EMPTY, X], [EMPTY, O, O], [X, EMPTY, EMPTY]]
    >>> player(board3)
    'O'
    """
    n_X = 0 
    n_O = 0
    for line in board:
        for elem in line:
            if elem == X:
                n_X += 1
            elif elem == O:
                n_O += 1
    return X if n_X == n_O else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    res = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                res.add((i,j))
    return res


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    valid_actions = actions(board)
    if action not in valid_actions:
        print(board)
        print(action)
        raise Exception('not a possible action')
    else:
        p = player(board)
        board_copy = copy.deepcopy(board)
        i, j = action
        board_copy[i][j] = p
        return board_copy

def winner(board):
    """
    Returns the winner of the game, if there is one.
    
    >>> board1 = [[EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY]]
    >>> winner(board1)
    
    >>> board2 = [[X, X, X], [EMPTY, O, O], [EMPTY, EMPTY, EMPTY]]
    >>> winner(board2)
    'X'
    >>> board3 = [[X, O, X], [EMPTY, X, O], [X, EMPTY, EMPTY]]
    >>> winner(board3)
    'X'
    """
    if (all([elem == X for elem in board[0]])
        or all([elem == X for elem in board[1]])
        or all([elem == X for elem in board[2]])
        or all([board[j][0] == X for j in range(3)])
        or all([board[j][1] == X for j in range(3)])
        or all([board[j][2] == X for j in range(3)])
        or all([board[x][x] == X for x in range(3)])
        or all([board[x][2-x] == X for x in range(3)])):
        return X
    elif (all([elem == O for elem in board[0]])
        or all([elem == O for elem in board[1]])
        or all([elem == O for elem in board[2]])
        or all([board[j][0] == O for j in range(3)])
        or all([board[j][1] == O for j in range(3)])
        or all([board[j][2] == O for j in range(3)])
        or all([board[x][x] == O for x in range(3)])
        or all([board[x][2-x] == O for x in range(3)])):
        return O
    else:
        return None




def terminal(board):
    """
    Returns True if game is over, False otherwise.

    >>> board1 = [[EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY], [EMPTY, EMPTY, EMPTY]]
    >>> terminal(board1)
    False
    >>> board2 = [[X, X, X], [EMPTY, O, O], [EMPTY, EMPTY, EMPTY]]
    >>> terminal(board2)
    True
    >>> board3 = [[X, O, X], [X, O, O], [O, X, X]]
    >>> terminal(board3)
    True
    """
    return winner(board) != None or all([board[i][j] != None for i in range(3) for j in range(3)])

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    w = winner(board)
    if w == X:
        return 1
    elif w == O:
        return -1
    else:
        return 0

def minimax(board, alpha = -2, beta = 2):
    """
    Returns the optimal action for the current player on the board.
    """
    if player(board) == 'X':
        best = [(-1, -1), -2]
    else:
        best = [(-1, -1), +2]
        
    if terminal(board):
        score = utility(board)
        return [(-1, -1), score]
    
    for action in actions(board):
        board2 = result(board, action)
        score = minimax(board2, alpha, beta)
        score[0] = action
        
        if player(board) == 'X':
            if score[1] > best[1]:
                best = score
                alpha = best[1]
                if beta <= alpha:
                    break
        else:
            if score[1] < best[1]:
                best = score
                beta = best[1]
                if beta <= alpha:
                    break
    return best


if __name__ == '__main__':
    import doctest
    doctest.testmod()