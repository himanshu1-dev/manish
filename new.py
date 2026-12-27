# print("hello")
# a=1+2
# print(a)



# tic toe game 

def print_board(board):
    print("\n")
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print("\n")

def check_winner(board, player):
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
        (0, 4, 8), (2, 4, 6)              # Diagonals
    ]
    return any(all(board[pos] == player for pos in combo) for combo in win_conditions)

def play_game():
    board = [str(i) for i in range(1, 10)]
    current_player = "X"
    moves = 0

    print("Welcome to Tic-Tac-Toe!")
    
    while True:
        print_board(board)
        choice = input(f"Player {current_player}, choose a position (1-9): ").strip()

        if not choice.isdigit() or not (1 <= int(choice) <= 9):
            print("Invalid input. Enter a number from 1 to 9.")
            continue

        index = int(choice) - 1
        if board[index] in ("X", "O"):
            print("That spot is already taken. Try again.")
            continue

        board[index] = current_player
        moves += 1

        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            break

        if moves == 9:
            print_board(board)
            print("It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    play_game()
