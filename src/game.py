def create_board():
    """Create an empty Tic-Tac-Toe board."""
    return [" "] * 9


def display_board(board):
    """Print the board in a readable 3x3 layout."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def display_position_guide():
    """Show players which number represents each board position."""
    print("Choose a position using these numbers:")
    print()
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    print()


def choose_human_mark():
    """Allow the human player to choose X or O."""
    while True:
        choice = input("Would you like to play as X or O? ").upper()

        if choice == "X" or choice == "O":
            return choice

        print("Please enter X or O.")


def get_player_move(board, human_mark):
    """Ask the human player for a valid, empty board position."""
    while True:
        choice = input(f"You are {human_mark}. Choose a position (1-9): ")

        if not choice.isdigit():
            print("Invalid input. Please enter a number from 1 to 9.")
            continue

        position = int(choice) - 1

        if position < 0 or position > 8:
            print("That position is outside the board. Choose 1 to 9.")
            continue

        if board[position] != " ":
            print("That position is already taken. Choose another one.")
            continue

        return position


def get_ai_move(board, difficulty):
    """
    Return a legal move for the AI.

    This is a temporary basic AI. Phase 2 will replace its
    first-available-move strategy with minimax.
    """
    for position in range(9):
        if board[position] == " ":
            return position


def place_mark(board, position, mark):
    """Place X or O at a valid board position."""
    board[position] = mark


def switch_player(current_mark):
    """Switch the active player between X and O."""
    if current_mark == "X":
        return "O"
    return "X"


def check_winner(board, mark):
    """Return True if the given mark has a winning combination."""
    winning_combinations = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for combination in winning_combinations:
        first, second, third = combination

        if (
            board[first] == mark
            and board[second] == mark
            and board[third] == mark
        ):
            return True

    return False


def is_draw(board):
    """Return True when the board is full with no remaining moves."""
    return " " not in board


def play_game():
    """Run one complete human-versus-computer game."""
    board = create_board()
    human_mark = choose_human_mark()
    ai_mark = switch_player(human_mark)
    current_mark = "X"
    difficulty = "easy"

    print(f"You are {human_mark}. The computer is {ai_mark}.")
    display_position_guide()

    while True:
        display_board(board)

        if current_mark == human_mark:
            position = get_player_move(board, human_mark)
        else:
            position = get_ai_move(board, difficulty)
            print(f"Computer chooses position {position + 1}.")

        place_mark(board, position, current_mark)

        if check_winner(board, current_mark):
            display_board(board)

            if current_mark == human_mark:
                print("You win!")
            else:
                print("The computer wins!")

            break

        if is_draw(board):
            display_board(board)
            print("The game is a draw!")
            break

        current_mark = switch_player(current_mark)


def ask_to_play_again():
    """Ask whether the user wants to start another game."""
    while True:
        answer = input("Would you like to play again? (y/n): ").lower()

        if answer == "y":
            return True

        if answer == "n":
            return False

        print("Please enter y for yes or n for no.")


def main():
    """Run the Tic-Tac-Toe application."""
    print("Welcome to AI Tic-Tac-Toe!")

    while True:
        play_game()

        if not ask_to_play_again():
            print("Thanks for playing. Goodbye!")
            break


if __name__ == "__main__":
    main()