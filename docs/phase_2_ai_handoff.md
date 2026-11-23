# Phase 2 AI Handoff: Tic-Tac-Toe Minimax Integration

## Current Project Components

The project has two user interfaces:

```text
src/game.py
```

The terminal-based version of the game.

```text
src/gui.py
```

The Tkinter graphical version of the game.

Both interfaces use shared core game functions and the same temporary computer-move function.

## Completed Phase 1 Features

The project already handles:

- Board creation and display
- Human choice of X or O
- Human input validation
- Turn management
- Win and draw detection
- Replay and exit flow in the terminal version
- Restart functionality in the graphical version
- Human-versus-computer gameplay
- A temporary basic computer opponent

## Board Representation

The board is a Python list containing nine strings:

```python
[" ", " ", " ", " ", " ", " ", " ", " ", " "]
```

The code uses positions 0 through 8:

```text
 0 | 1 | 2
---+---+---
 3 | 4 | 5
---+---+---
 6 | 7 | 8
```

- `"X"` represents player X.
- `"O"` represents player O.
- `" "` represents an empty square.

## Existing Shared Functions

```python
create_board()
place_mark(board, position, mark)
switch_player(current_mark)
check_winner(board, mark)
is_draw(board)
get_ai_move(board, difficulty)
```

The game interfaces currently call:

```python
position = get_ai_move(board, difficulty)
```

The returned position is then placed on the board by the interface.

## Current Basic AI

The current `get_ai_move(board, difficulty)` function uses a temporary strategy: it returns the first available board position.

This function does not modify the board directly. It only returns a legal move. This behavior should be preserved when minimax is implemented.

## Recommended Minimax Integration

The minimax AI will need to know whether it is playing as X or O. The recommended function signature is:

```python
get_ai_move(board, difficulty, ai_mark)
```

The terminal and graphical interface calls should then be updated to pass the computer’s mark:

```python
position = get_ai_move(board, difficulty, ai_mark)
```

The minimax function should:

- Accept the current board, selected difficulty, and AI mark.
- Return an integer from 0 to 8.
- Return only an empty board position.
- Avoid permanently changing the original board while searching.
- Evaluate AI wins positively.
- Evaluate human wins negatively.
- Evaluate draws neutrally.
- Select the best available move.

## Recommended Phase 2 Work

1. Implement minimax for optimal move selection.
2. Add Easy, Medium, and Hard difficulty modes.
3. Use depth limits for Easy and Medium modes.
4. Use full-depth minimax for Hard mode.
5. Add alpha-beta pruning.
6. Measure decision time with and without pruning.
7. Count evaluated game states with and without pruning.
8. Confirm that the minimax AI works in both the terminal and graphical interfaces.
9. Verify that Hard mode does not lose when it plays correctly.

## Integration Reminder

Do not rewrite the board-display, click-handling, terminal-input, or end-game logic unless necessary. The AI should focus on choosing the best legal board position. Once `get_ai_move` is upgraded, both existing interfaces will automatically use the improved AI.