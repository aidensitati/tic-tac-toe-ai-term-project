import tkinter as tk

try:
    from .game import (
        SearchStats,
        check_winner,
        create_board,
        get_ai_move,
        is_draw,
        place_mark,
        switch_player,
    )
except ImportError:
    from game import (
        SearchStats,
        check_winner,
        create_board,
        get_ai_move,
        is_draw,
        place_mark,
        switch_player,
    )


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Tic-Tac-Toe")
        self.root.resizable(False, False)

        self.human_mark = tk.StringVar(value="X")
        self.difficulty = tk.StringVar(value="easy")
        self.use_alpha_beta = tk.BooleanVar(value=True)
        self.ai_mark = "O"
        self.current_mark = "X"
        self.board = create_board()
        self.game_over = False
        self.buttons = []

        self.build_interface()
        self.new_game()

    def build_interface(self):
        title = tk.Label(
            self.root,
            text="AI Tic-Tac-Toe",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=(15, 5))

        choice_frame = tk.Frame(self.root)
        choice_frame.pack(pady=5)

        tk.Label(choice_frame, text="Play as:").pack(side="left", padx=5)

        tk.Radiobutton(
            choice_frame,
            text="X",
            variable=self.human_mark,
            value="X"
        ).pack(side="left")

        tk.Radiobutton(
            choice_frame,
            text="O",
            variable=self.human_mark,
            value="O"
        ).pack(side="left")

        tk.Button(
            choice_frame,
            text="Start New Game",
            command=self.new_game
        ).pack(side="left", padx=10)

        settings_frame = tk.Frame(self.root)
        settings_frame.pack(pady=(4, 0))

        tk.Label(settings_frame, text="Difficulty:").pack(side="left", padx=(0, 4))
        tk.OptionMenu(
            settings_frame,
            self.difficulty,
            "easy",
            "medium",
            "hard",
        ).pack(side="left")
        tk.Checkbutton(
            settings_frame,
            text="Alpha-beta pruning",
            variable=self.use_alpha_beta,
        ).pack(side="left", padx=8)

        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 11)
        )
        self.status_label.pack(pady=8)

        self.search_label = tk.Label(
            self.root,
            text="Last AI search: not run",
            font=("Arial", 9),
        )
        self.search_label.pack(pady=(0, 5))

        board_frame = tk.Frame(self.root)
        board_frame.pack(padx=15, pady=5)

        for position in range(9):
            button = tk.Button(
                board_frame,
                text="",
                font=("Arial", 24, "bold"),
                width=4,
                height=2,
                command=lambda pos=position: self.handle_human_move(pos)
            )

            button.grid(row=position // 3, column=position % 3, padx=3, pady=3)
            self.buttons.append(button)

        tk.Button(
            self.root,
            text="Restart Game",
            command=self.new_game,
            font=("Arial", 10, "bold")
        ).pack(pady=(10, 15))

    def new_game(self):
        self.board = create_board()
        self.ai_mark = switch_player(self.human_mark.get())
        self.current_mark = "X"
        self.game_over = False
        self.search_label.config(text="Last AI search: not run")

        for button in self.buttons:
            button.config(text="", state="normal")

        self.status_label.config(
            text=f"You are {self.human_mark.get()}. Computer is {self.ai_mark}."
        )

        if self.current_mark == self.ai_mark:
            self.status_label.config(text="Computer is thinking...")
            self.root.after(500, self.computer_move)
        else:
            self.status_label.config(text="Your turn: choose a square.")

    def update_board_buttons(self):
        for position, button in enumerate(self.buttons):
            mark = self.board[position]
            button.config(text=mark)

            if mark != " ":
                button.config(state="disabled")

    def handle_human_move(self, position):
        if self.game_over:
            return

        if self.current_mark != self.human_mark.get():
            return

        if self.board[position] != " ":
            return

        place_mark(self.board, position, self.human_mark.get())
        self.update_board_buttons()

        if self.check_game_end(self.human_mark.get()):
            return

        self.current_mark = self.ai_mark
        self.status_label.config(text="Computer is thinking...")
        self.root.after(500, self.computer_move)

    def computer_move(self):
        if self.game_over:
            return

        stats = SearchStats()
        position = get_ai_move(
            self.board,
            self.difficulty.get(),
            self.ai_mark,
            self.use_alpha_beta.get(),
            stats,
        )

        if position is None:
            return

        self.search_label.config(
            text=(
                f"Last AI search: {stats.nodes:,} nodes, {stats.leaves:,} leaves, "
                f"{stats.cutoffs:,} cutoffs, {stats.elapsed_seconds * 1000:.3f} ms"
            )
        )

        place_mark(self.board, position, self.ai_mark)
        self.update_board_buttons()

        if self.check_game_end(self.ai_mark):
            return

        self.current_mark = self.human_mark.get()
        self.status_label.config(text="Your turn: choose a square.")

    def check_game_end(self, mark):
        if check_winner(self.board, mark):
            self.game_over = True

            if mark == self.human_mark.get():
                self.status_label.config(text="You win!")
            else:
                self.status_label.config(text="Computer wins!")

            self.disable_board()
            return True

        if is_draw(self.board):
            self.game_over = True
            self.status_label.config(text="The game is a draw!")
            self.disable_board()
            return True

        return False

    def disable_board(self):
        for button in self.buttons:
            button.config(state="disabled")


def main():
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
