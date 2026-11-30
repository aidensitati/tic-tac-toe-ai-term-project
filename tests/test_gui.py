import unittest
from types import SimpleNamespace

from src.game import create_board
from src.gui import TicTacToeGUI


class FakeVariable:
    def __init__(self, value):
        self.value = value

    def get(self):
        return self.value


class FakeLabel:
    def __init__(self):
        self.values = {}

    def config(self, **values):
        self.values.update(values)


class TestTicTacToeGUI(unittest.TestCase):
    def test_computer_move_uses_shared_ai_and_updates_statistics(self):
        gui = SimpleNamespace(
            game_over=False,
            ai_mark="X",
            board=create_board(),
            difficulty=FakeVariable("hard"),
            use_alpha_beta=FakeVariable(True),
            human_mark=FakeVariable("O"),
            current_mark="X",
            search_label=FakeLabel(),
            status_label=FakeLabel(),
            update_board_buttons=lambda: None,
            check_game_end=lambda mark: False,
        )

        TicTacToeGUI.computer_move(gui)

        self.assertEqual(gui.board.count("X"), 1)
        self.assertEqual(gui.board.count("O"), 0)
        self.assertEqual(gui.current_mark, "O")
        self.assertIn("nodes", gui.search_label.values["text"])
        self.assertEqual(
            gui.status_label.values["text"],
            "Your turn: choose a square.",
        )


if __name__ == "__main__":
    unittest.main()
