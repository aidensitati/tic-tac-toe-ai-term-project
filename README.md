# AI Tic-Tac-Toe

A Tic-Tac-Toe application written in Python. The project includes both a terminal version and a graphical interface. It currently supports human-versus-computer play and is prepared for a future minimax AI implementation.

## Features

- 3×3 Tic-Tac-Toe board
- Terminal and graphical Tkinter interfaces
- Human player chooses X or O
- Computer automatically plays the other mark
- Input validation for invalid, out-of-range, and occupied positions
- Win detection for all rows, columns, and diagonals
- Draw detection
- Replay and exit options in the terminal version
- Restart button in the graphical version
- Temporary basic computer strategy
- Modular AI integration point for minimax and alpha-beta pruning

## Requirements

- Python 3.13 or later
- VS Code or another Python-compatible code editor

No external Python packages are required. Tkinter is included with standard Windows Python installations.

## Run the Terminal Version

From the main project folder, run:

```powershell
python .\src\game.py
```

## Run the Graphical Version

From the main project folder, run:

```powershell
python .\src\gui.py
```

## Run the Automated Tests

From the main project folder, run:

```powershell
python -m unittest discover -s tests -v
```

All tests should pass and end with:

```text
OK
```

## How to Play

1. Run either version of the game.
2. Choose whether to play as X or O.
3. In the terminal version, enter a board position from 1 to 9.
4. In the graphical version, click an empty square.
5. The computer will automatically make its move.
6. Continue until a player wins or the game ends in a draw.
7. Start a new game or exit when prompted.

## Board Position Guide

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

## Project Structure

```text
tic-tac-toe-ai/
├── src/
│   ├── __init__.py
│   ├── game.py
│   └── gui.py
├── tests/
│   ├── test_game.py
│   └── manual_test_cases.md
├── docs/
│   └── phase_2_ai_handoff.md
├── screenshots/
└── README.md
```

## Team Roles

- Phase 1: Game foundation, interfaces, user interaction, testing, documentation, and AI integration setup
- Phase 2: Minimax algorithm, difficulty levels, alpha-beta pruning, AI performance analysis, and final integration

## Future Development

The computer currently chooses the first legal square. In Phase 2, the temporary strategy will be replaced with minimax and alpha-beta pruning. This will improve the computer opponent in both the terminal and graphical interfaces.