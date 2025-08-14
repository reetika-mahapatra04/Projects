import math
from typing import List, Optional, Tuple

# Board utilities
def create_board() -> List[str]:
    return [" "] * 9

def print_board(board: List[str]) -> None:
    print()
    for r in range(3):
        row = board[r*3:(r+1)*3]
        print(" " + " | ".join(row))
        if r < 2:
            print("---+---+---")
    print()

def available_moves(board: List[str]) -> List[int]:
    return [i for i, v in enumerate(board) if v == " "]

def make_move(board: List[str], index: int, player: str) -> None:
    board[index] = player

def check_winner(board: List[str]) -> Optional[str]:
    wins = [
        (0,1,2), (3,4,5), (6,7,8),  # rows
        (0,3,6), (1,4,7), (2,5,8),  # cols
        (0,4,8), (2,4,6)            # diags
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]
    if " " not in board:
        return "Draw"
    return None

# Minimax AI
def minimax(board: List[str], ai: str, human: str, is_maximizing: bool) -> Tuple[int, Optional[int]]:
    winner = check_winner(board)
    if winner == ai:
        return (1, None)
    if winner == human:
        return (-1, None)
    if winner == "Draw":
        return (0, None)

    best_move = None
    if is_maximizing:
        best_score = -math.inf
        for idx in available_moves(board):
            board[idx] = ai
            score, _ = minimax(board, ai, human, False)
            board[idx] = " "
            if score > best_score:
                best_score = score
                best_move = idx
        return best_score, best_move
    else:
        best_score = math.inf
        for idx in available_moves(board):
            board[idx] = human
            score, _ = minimax(board, ai, human, True)
            board[idx] = " "
            if score < best_score:
                best_score = score
                best_move = idx
        return best_score, best_move

def best_ai_move(board: List[str], ai: str, human: str) -> int:
    _, move = minimax(board, ai, human, True)
    return move if move is not None else available_moves(board)[0]

# Game modes
def two_player_mode():
    board = create_board()
    current = "X"
    while True:
        print_board(board)
        move = input(f"Player {current}, choose your move (1-9): ")
        if not move.isdigit():
            print("Please enter a number 1-9.")
            continue
        idx = int(move) - 1
        if idx < 0 or idx >= 9 or board[idx] != " ":
            print("Invalid move. Try again.")
            continue
        make_move(board, idx, current)
        winner = check_winner(board)
        if winner:
            print_board(board)
            if winner == "Draw":
                print("The game is a draw.")
            else:
                print(f"Player {winner} wins!")
            break
        current = "O" if current == "X" else "X"

def single_player_mode(ai_plays: str):
    board = create_board()
    human = "X"  # default, could be changed below
    ai = ai_plays
    # Ask who starts (we'll let user decide). If human is X or O
    while True:
        first = input("Who goes first? (H)uman or (A)I? ").strip().lower()
        if first in ("h", "human"):
            human = "X"  # human starts as X
            ai = ai
            break
        elif first in ("a", "ai"):
            # AI starts; we set human to the other mark
            human = "O" if ai == "X" else "X"
            break
        else:
            print("Please enter H or A.")

    # If AI starts, make the first move as AI
    while True:
        print_board(board)
        winner = check_winner(board)
        if winner:
            if winner == "Draw":
                print("The game is a draw.")
            else:
                print(f"{winner} wins the game!")
            break

        if human == "X" and board.count(" ") != 9:  # human has moved before AI
            pass

        # Determine whose turn it is
        current_turn = "X" if board.count("X") == board.count("O") else "O"

        if current_turn == human:
            # Human turn
            while True:
                move = input(f"Your move ({human}). Choose 1-9: ")
                if not move.isdigit():
                    print("Please enter a number 1-9.")
                    continue
                idx = int(move) - 1
                if idx < 0 or idx >= 9 or board[idx] != " ":
                    print("Invalid move. Try again.")
                    continue
                make_move(board, idx, human)
                break
        else:
            # AI turn
            idx = best_ai_move(board, ai, human)
            make_move(board, idx, ai)
            print(f"AI plays at {idx+1}")

        # Loop continues to check winner

def main():
    print("Welcome to Tic Tac Toe (Python)")
    print("Modes:")
    print("1) Two Players (hot-seat)")
    print("2) Single Player vs AI")
    while True:
        choice = input("Choose mode (1 or 2): ").strip()
        if choice not in ("1", "2"):
            print("Please enter 1 or 2.")
            continue
        if choice == "1":
            two_player_mode()
        else:
            # Let user choose which side AI plays
            while True:
                ai_choice = input("Who should AI play as? (X/O): ").strip().upper()
                if ai_choice in ("X", "O"):
                    break
                print("Please choose X or O.")
            single_player_mode(ai_choice)
        # After a game, ask to play again
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break

if _name_ == "_main_":
    main()
