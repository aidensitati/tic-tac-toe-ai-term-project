import unittest

from src.game import (
    DIFFICULTY_DEPTHS,
    SearchStats,
    create_board,
    place_mark,
    switch_player,
    check_winner,
    is_draw,
    get_ai_move,
    minimax,
)


class TestTicTacToeGame(unittest.TestCase):

    def test_create_board(self):
        board = create_board()

        self.assertEqual(len(board), 9)
        self.assertEqual(board, [" "] * 9)

    def test_place_mark(self):
        board = create_board()

        place_mark(board, 4, "X")

        self.assertEqual(board[4], "X")

    def test_switch_player(self):
        self.assertEqual(switch_player("X"), "O")
        self.assertEqual(switch_player("O"), "X")

    def test_all_winning_combinations(self):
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
            board = create_board()

            for position in combination:
                place_mark(board, position, "X")

            self.assertTrue(check_winner(board, "X"))

    def test_no_winner_on_new_board(self):
        board = create_board()

        self.assertFalse(check_winner(board, "X"))
        self.assertFalse(check_winner(board, "O"))

    def test_draw(self):
        board = ["X", "O", "X",
                 "X", "O", "O",
                 "O", "X", "X"]

        self.assertTrue(is_draw(board))

    def test_not_draw(self):
        board = create_board()

        self.assertFalse(is_draw(board))

    def test_basic_ai_selects_legal_move(self):
        board = ["X", "O", " ", " ", " ", " ", " ", " ", " "]
        original_board = board.copy()

        move = get_ai_move(board, "easy", "O")

        self.assertIn(move, range(9))
        self.assertEqual(board[move], " ")
        self.assertEqual(board, original_board)

    def test_ai_takes_an_immediate_win(self):
        board = ["X", "X", " ", "O", "O", " ", " ", " ", " "]

        self.assertEqual(get_ai_move(board, "hard", "X"), 2)

    def test_ai_blocks_an_immediate_loss(self):
        board = ["X", "X", " ", " ", "O", " ", " ", " ", " "]

        self.assertEqual(get_ai_move(board, "medium", "O"), 2)

    def test_difficulty_depths(self):
        self.assertEqual(DIFFICULTY_DEPTHS, {
            "easy": 2,
            "medium": 4,
            "hard": None,
        })

    def test_alpha_beta_preserves_the_minimax_value(self):
        positions = [
            (create_board(), "X"),
            (["X", " ", " ", " ", "O", " ", " ", " ", " "], "X"),
            (["X", "X", " ", "O", " ", " ", " ", " ", " "], "X"),
        ]

        for board, current_mark in positions:
            plain_value = minimax(
                board.copy(), current_mark, current_mark,
                use_alpha_beta=False,
            )
            pruned_value = minimax(
                board.copy(), current_mark, current_mark,
                use_alpha_beta=True,
            )
            self.assertEqual(pruned_value, plain_value)

    def test_search_counters_are_recorded(self):
        board = create_board()
        stats = SearchStats()

        get_ai_move(board, "hard", "X", stats=stats)

        self.assertGreater(stats.nodes, 0)
        self.assertGreater(stats.leaves, 0)
        self.assertGreaterEqual(stats.cutoffs, 0)
        self.assertGreaterEqual(stats.elapsed_seconds, 0)
        self.assertEqual(board, create_board())

    def test_hard_ai_never_loses_against_legal_human_play(self):
        def can_hold_a_draw(board, current_mark, human_mark, ai_mark, visited):
            key = (tuple(board), current_mark, ai_mark)
            if key in visited:
                return True
            visited.add(key)

            if check_winner(board, human_mark):
                return False
            if check_winner(board, ai_mark) or is_draw(board):
                return True

            if current_mark == ai_mark:
                position = get_ai_move(board, "hard", ai_mark)
                board[position] = ai_mark
                safe = can_hold_a_draw(
                    board, human_mark, human_mark, ai_mark, visited
                )
                board[position] = " "
                return safe

            for position, mark in enumerate(board):
                if mark != " ":
                    continue
                board[position] = human_mark
                safe = can_hold_a_draw(
                    board, ai_mark, human_mark, ai_mark, visited
                )
                board[position] = " "
                if not safe:
                    return False
            return True

        for human_mark in ("X", "O"):
            ai_mark = switch_player(human_mark)
            with self.subTest(ai_mark=ai_mark):
                self.assertTrue(
                    can_hold_a_draw(
                        create_board(), "X", human_mark, ai_mark, set()
                    )
                )


if __name__ == "__main__":
    unittest.main()
