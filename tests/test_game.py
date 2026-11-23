import unittest

from src.game import (
    create_board,
    place_mark,
    switch_player,
    check_winner,
    is_draw,
    get_ai_move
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

        move = get_ai_move(board, "easy")

        self.assertEqual(move, 2)
        self.assertEqual(board[move], " ")


if __name__ == "__main__":
    unittest.main()