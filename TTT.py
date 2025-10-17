# The game board is a list of 9 elements
board = [' ' for _ in range(9)]

def display_board():
    """Prints the current state of the board."""
    print("-------------")
    print(f"| {board[0]} | {board[1]} | {board[2]} |")
    print("-------------")
    print(f"| {board[3]} | {board[4]} | {board[5]} |")
    print("-------------")
    print(f"| {board[6]} | {board[7]} | {board[8]} |")
    print("-------------")

def check_win(player):
    """Checks all winning conditions (rows, columns, and diagonals)."""
    # Winning combinations
    win_combos = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)             # Diagonals
    ]
    for combo in win_combos:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
    return False

def check_tie():
    """Checks if all spots on the board are filled."""
    return ' ' not in board

def player_move(player):
    """Manages player input and validates the move."""
    while True:
        try:
            move = int(input(f"Player {player}, enter your move (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] == ' ':
                board[move] = player
                break
            else:
                print("Invalid move. The spot is already taken or out of range. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 9.")

def tic_tac_toe():
    """Main function to run the game."""
    current_player = 'X'
    game_over = False

    while not game_over:
        display_board()
        player_move(current_player)

        if check_win(current_player):
            display_board()
            print(f"Player {current_player} wins! 🎉")
            game_over = True
        elif check_tie():
            display_board()
            print("It's a tie! 🤝")
            game_over = True
        else:
            # Switch players
            current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    tic_tac_toe()