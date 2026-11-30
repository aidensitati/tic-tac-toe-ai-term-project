import argparse
from dataclasses import dataclass
from statistics import mean
from time import perf_counter


WIN_SCORE = 100
WINNING_COMBINATIONS = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)
DIFFICULTY_DEPTHS = {"easy": 2, "medium": 4, "hard": None}


@dataclass
class SearchStats:
    """Counts and timing for one AI move search."""

    nodes: int = 0
    leaves: int = 0
    cutoffs: int = 0
    elapsed_seconds: float = 0.0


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


def evaluate_position(board, ai_mark):
    """Score open winning lines from the AI's point of view."""
    human_mark = switch_player(ai_mark)
    line_weights = {1: 1, 2: 8}
    score = 0

    for line in WINNING_COMBINATIONS:
        marks = [board[position] for position in line]
        ai_count = marks.count(ai_mark)
        human_count = marks.count(human_mark)

        if human_count == 0:
            score += line_weights.get(ai_count, 0)
        if ai_count == 0:
            score -= line_weights.get(human_count, 0)

    return score


def minimax(board, ai_mark, current_mark=None, depth=0, alpha=-float("inf"),
            beta=float("inf"), use_alpha_beta=True, max_depth=None, stats=None):
    """Return the minimax score for a board, optionally stopping at a depth."""
    if stats is not None:
        stats.nodes += 1

    human_mark = switch_player(ai_mark)

    if check_winner(board, ai_mark):
        if stats is not None:
            stats.leaves += 1
        return WIN_SCORE - depth
    if check_winner(board, human_mark):
        if stats is not None:
            stats.leaves += 1
        return -WIN_SCORE + depth
    if is_draw(board):
        if stats is not None:
            stats.leaves += 1
        return 0
    if max_depth is not None and depth >= max_depth:
        if stats is not None:
            stats.leaves += 1
        return evaluate_position(board, ai_mark)

    if current_mark is None:
        current_mark = "X" if board.count("X") == board.count("O") else "O"

    maximizing = current_mark == ai_mark
    best_score = -float("inf") if maximizing else float("inf")

    for position, mark in enumerate(board):
        if mark != " ":
            continue

        board[position] = current_mark
        try:
            score = minimax(
                board,
                ai_mark,
                switch_player(current_mark),
                depth + 1,
                alpha,
                beta,
                use_alpha_beta,
                max_depth,
                stats,
            )
        finally:
            board[position] = " "

        if maximizing:
            best_score = max(best_score, score)
            if use_alpha_beta:
                alpha = max(alpha, best_score)
        else:
            best_score = min(best_score, score)
            if use_alpha_beta:
                beta = min(beta, best_score)

        if use_alpha_beta and alpha >= beta:
            if stats is not None:
                stats.cutoffs += 1
            break

    return int(best_score)


def _normalise_difficulty(difficulty):
    """Return one of the supported difficulty names."""
    difficulty = str(difficulty).strip().lower()
    if difficulty not in DIFFICULTY_DEPTHS:
        raise ValueError("difficulty must be easy, medium, or hard")
    return difficulty


def choose_ai_move(board, difficulty="easy", ai_mark=None, use_alpha_beta=True):
    """Choose a move and return it with search counters and elapsed time."""
    difficulty = _normalise_difficulty(difficulty)
    legal_moves = [position for position, mark in enumerate(board) if mark == " "]
    stats = SearchStats(nodes=1)  # Include the root decision in the node count.

    if not legal_moves:
        return None, stats

    if ai_mark is None:
        # Compatibility for callers using the old two-argument function.
        ai_mark = "O" if board.count("X") >= board.count("O") else "X"
    if ai_mark not in ("X", "O"):
        raise ValueError("ai_mark must be 'X' or 'O'")

    depth_limit = DIFFICULTY_DEPTHS[difficulty]
    best_move = legal_moves[0]
    best_score = -float("inf")
    alpha = -float("inf")
    started = perf_counter()

    for position in legal_moves:
        board[position] = ai_mark
        try:
            score = minimax(
                board,
                ai_mark,
                switch_player(ai_mark),
                depth=1,
                alpha=alpha,
                beta=float("inf"),
                use_alpha_beta=use_alpha_beta,
                max_depth=depth_limit,
                stats=stats,
            )
        finally:
            board[position] = " "

        if score > best_score:
            best_score = score
            best_move = position
        if use_alpha_beta:
            alpha = max(alpha, best_score)

    stats.elapsed_seconds = perf_counter() - started
    return best_move, stats


def get_ai_move(board, difficulty="easy", ai_mark=None, use_alpha_beta=True,
                stats=None):
    """Return a legal move; optionally copy search counters into ``stats``."""
    move, measured = choose_ai_move(board, difficulty, ai_mark, use_alpha_beta)
    if stats is not None:
        stats.nodes = measured.nodes
        stats.leaves = measured.leaves
        stats.cutoffs = measured.cutoffs
        stats.elapsed_seconds = measured.elapsed_seconds
    return move


def reachable_positions():
    """Return each distinct legal, nonterminal board and its side to move."""
    positions = []
    seen = set()

    def visit(board, current_mark):
        key = (tuple(board), current_mark)
        if key in seen:
            return
        seen.add(key)

        if check_winner(board, "X") or check_winner(board, "O") or is_draw(board):
            return

        positions.append((board.copy(), current_mark))
        for position, mark in enumerate(board):
            if mark == " ":
                board[position] = current_mark
                visit(board, switch_player(current_mark))
                board[position] = " "

    visit(create_board(), "X")
    return positions


def benchmark_ai(runs=1):
    """Compare full-depth minimax with and without alpha-beta pruning."""
    if runs < 1:
        raise ValueError("runs must be at least 1")

    positions = reachable_positions()
    print(f"Benchmarking {len(positions):,} distinct nonterminal positions")
    print(f"Measured passes per method: {runs} (plus one warm-up)\n")
    results = {}

    for use_alpha_beta in (False, True):
        # Warm up interpreter and caches without including this pass in timings.
        for board, current_mark in positions:
            minimax(board.copy(), current_mark, current_mark,
                    use_alpha_beta=use_alpha_beta)

        elapsed_runs = []
        last_nodes = 0
        last_leaves = 0
        last_cutoffs = 0
        last_scores = []

        for _ in range(runs):
            started = perf_counter()
            nodes = 0
            leaves = 0
            cutoffs = 0
            scores = []

            for board, current_mark in positions:
                stats = SearchStats()
                score = minimax(
                    board.copy(), current_mark, current_mark,
                    use_alpha_beta=use_alpha_beta, stats=stats
                )
                nodes += stats.nodes
                leaves += stats.leaves
                cutoffs += stats.cutoffs
                scores.append(score)

            elapsed_runs.append(perf_counter() - started)
            last_nodes, last_leaves, last_cutoffs = nodes, leaves, cutoffs
            last_scores = scores

        results[use_alpha_beta] = (
            last_nodes, last_leaves, last_cutoffs, elapsed_runs, last_scores
        )

    plain = results[False]
    pruned = results[True]
    node_reduction = (1 - pruned[0] / plain[0]) * 100 if plain[0] else 0
    speed_up = mean(plain[3]) / mean(pruned[3]) if mean(pruned[3]) else float("inf")

    print(f"{'Method':<24} {'Nodes/pass':>13} {'Leaves/pass':>13} "
          f"{'Mean time':>13} {'Cutoffs/pass':>14}")
    print("-" * 82)
    print(f"{'Minimax':<24} {plain[0]:>13,} {plain[1]:>13,} "
          f"{mean(plain[3]) * 1000:>10.2f} ms {plain[2]:>14,}")
    print(f"{'Minimax + alpha-beta':<24} {pruned[0]:>13,} {pruned[1]:>13,} "
          f"{mean(pruned[3]) * 1000:>10.2f} ms {pruned[2]:>14,}")
    print(f"\nNode reduction: {node_reduction:.1f}%")
    print(f"Observed speed-up: {speed_up:.2f}x")
    print(f"Search values match: {'yes' if plain[4] == pruned[4] else 'NO'}")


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
    for combination in WINNING_COMBINATIONS:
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


def ask_difficulty():
    """Ask the terminal player to select a search depth."""
    while True:
        difficulty = input("Difficulty (easy / medium / hard): ").strip().lower()
        if difficulty in DIFFICULTY_DEPTHS:
            return difficulty
        print("Please enter easy, medium, or hard.")


def ask_alpha_beta():
    """Ask whether the AI should use alpha-beta pruning."""
    while True:
        answer = input("Use alpha-beta pruning? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter y or n.")


def play_game():
    """Run one complete human-versus-computer game."""
    board = create_board()
    human_mark = choose_human_mark()
    ai_mark = switch_player(human_mark)
    current_mark = "X"
    difficulty = ask_difficulty()
    use_alpha_beta = ask_alpha_beta()

    print(f"You are {human_mark}. The computer is {ai_mark}.")
    display_position_guide()

    while True:
        display_board(board)

        if current_mark == human_mark:
            position = get_player_move(board, human_mark)
        else:
            stats = SearchStats()
            position = get_ai_move(
                board, difficulty, ai_mark, use_alpha_beta, stats
            )
            print(
                f"Computer chooses position {position + 1} "
                f"({stats.nodes:,} nodes, {stats.leaves:,} leaves, "
                f"{stats.cutoffs:,} cutoffs, "
                f"{stats.elapsed_seconds * 1000:.3f} ms)."
            )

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
    parser = argparse.ArgumentParser(description="Human vs AI Tic-Tac-Toe")
    parser.add_argument(
        "--benchmark",
        action="store_true",
        help="compare minimax and alpha-beta over all reachable positions",
    )
    parser.add_argument(
        "--benchmark-runs",
        type=int,
        default=1,
        help="measured benchmark passes per method (default: 1)",
    )
    arguments = parser.parse_args()

    if arguments.benchmark:
        if arguments.benchmark_runs < 1:
            parser.error("--benchmark-runs must be at least 1")
        benchmark_ai(arguments.benchmark_runs)
    else:
        main()
