
import tkinter as tk

try:
    from .game import (
        check_winner,
        create_board,
        get_ai_move,
        is_draw,
        place_mark,
        switch_player,
    )
except ImportError:
    from game import (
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

        # Keeps track of scheduled callbacks.
        self.after_id = None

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

        tk.Label(
            settings_frame,
            text="Difficulty:"
        ).pack(side="left", padx=(0, 4))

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

        # AI thinking panel.
        thinking_frame = tk.LabelFrame(
            self.root,
            text="Computer's Thought Process",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=10,
        )
        thinking_frame.pack(
            padx=15,
            pady=(0, 10),
            fill="x"
        )

        self.thinking_label = tk.Label(
            thinking_frame,
            text="Waiting for the game to begin...",
            font=("Arial", 10),
            wraplength=300,
            justify="center",
            height=2,
        )
        self.thinking_label.pack()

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

            button.grid(
                row=position // 3,
                column=position % 3,
                padx=3,
                pady=3
            )

            self.buttons.append(button)

        tk.Button(
            self.root,
            text="Restart Game",
            command=self.new_game,
            font=("Arial", 10, "bold")
        ).pack(pady=(10, 15))

    def cancel_pending_callback(self):
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def new_game(self):
        # Prevent callbacks from an earlier game from running.
        self.cancel_pending_callback()

        self.board = create_board()
        self.ai_mark = switch_player(self.human_mark.get())
        self.current_mark = "X"
        self.game_over = False

        for button in self.buttons:
            button.config(text="", state="normal")

        self.status_label.config(
            text=f"You are {self.human_mark.get()}. "
                 f"Computer is {self.ai_mark}."
        )

        self.thinking_label.config(
            text="Waiting for the game to begin..."
        )

        if self.current_mark == self.ai_mark:
            self.start_computer_turn()
        else:
            self.status_label.config(
                text="Your turn: choose a square."
            )

    def update_board_buttons(self):
        for position, button in enumerate(self.buttons):
            mark = self.board[position]
            button.config(text=mark)

            if mark != " ":
                button.config(state="disabled")

    def get_immediate_winning_moves(self, mark):
        """
        Find positions where the specified mark could win immediately.
        The actual game board is not modified.
        """
        winning_moves = []

        for position in range(9):
            if self.board[position] == " ":
                test_board = self.board.copy()

                place_mark(test_board, position, mark)

                if check_winner(test_board, mark):
                    winning_moves.append(position)

        return winning_moves

    def get_thinking_messages(self):
        """
        Generate messages based on the actual board situation.
        """

        ai_winning_moves = self.get_immediate_winning_moves(
            self.ai_mark
        )

        human_winning_moves = self.get_immediate_winning_moves(
            self.human_mark.get()
        )

        messages = [
            "Analyzing the current board..."
        ]

        if ai_winning_moves:
            messages.extend([
                "A winning opportunity is available.",
                "Evaluating the available winning moves...",
                "Selecting the best move to secure victory..."
            ])

        elif human_winning_moves:
            messages.extend([
                "An immediate threat has been detected.",
                "Evaluating moves that prevent your victory...",
                "Selecting the strongest defensive move..."
            ])

        else:
            messages.extend([
                "Evaluating the available positions...",
                "Considering possible future board configurations...",
                "Comparing the potential outcomes of each move...",
                "Selecting the most promising move..."
            ])

        return messages

    def start_computer_turn(self):
        if self.game_over:
            return

        self.current_mark = self.ai_mark

        self.status_label.config(
            text="Computer is thinking..."
        )

        messages = self.get_thinking_messages()

        self.show_thinking_message(messages, 0)

    def show_thinking_message(self, messages, index):
        if self.game_over:
            return

        self.after_id = None

        if index < len(messages):
            self.thinking_label.config(
                text=messages[index]
            )

            # Display the next message after 900 milliseconds.
            self.after_id = self.root.after(
                900,
                lambda: self.show_thinking_message(
                    messages,
                    index + 1
                )
            )

        else:
            # Give the final message a brief moment before moving.
            self.after_id = self.root.after(
                500,
                self.computer_move
            )

    def handle_human_move(self, position):
        if self.game_over:
            return

        if self.current_mark != self.human_mark.get():
            return

        if self.board[position] != " ":
            return

        place_mark(
            self.board,
            position,
            self.human_mark.get()
        )

        self.update_board_buttons()

        if self.check_game_end(self.human_mark.get()):
            return

        self.start_computer_turn()

    def computer_move(self):
        self.after_id = None

        if self.game_over:
            return

        position = get_ai_move(
            self.board,
            self.difficulty.get(),
            self.ai_mark,
            self.use_alpha_beta.get(),
        )

        if position is None:
            return

        place_mark(
            self.board,
            position,
            self.ai_mark
        )

        self.update_board_buttons()

        if self.check_game_end(self.ai_mark):
            return

        self.current_mark = self.human_mark.get()

        self.thinking_label.config(
            text="Move complete. Waiting for your next move."
        )

        self.status_label.config(
            text="Your turn: choose a square."
        )

    def check_game_end(self, mark):
        if check_winner(self.board, mark):
            self.game_over = True

            if mark == self.human_mark.get():
                self.status_label.config(text="You win!")
            else:
                self.status_label.config(text="Computer wins!")

            self.thinking_label.config(
                text="Game over. The match has concluded."
            )

            self.disable_board()
            return True

        if is_draw(self.board):
            self.game_over = True

            self.status_label.config(
                text="The game is a draw!"
            )

            self.thinking_label.config(
                text="Game over. Neither player won."
            )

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

