# AI Tic-Tac-Toe

A Tic-Tac-Toe application written in Python with terminal and Tkinter interfaces. Both versions use the same minimax computer player, selectable difficulty, and optional alpha-beta pruning.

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
- Minimax AI shared by the terminal and graphical interfaces
- Easy (2-ply), Medium (4-ply), and Hard (full-game) difficulty levels
- Optional alpha-beta pruning
- Search node, leaf, cutoff, and elapsed-time reporting

## Requirements

- Python 3.13 or later
- VS Code or another Python-compatible code editor

No external Python packages are required. Tkinter is included with standard Windows Python installations.

## Run the Terminal Version

From the main project folder, run:

```powershell
python .\src\game.py
```

Choose your mark, difficulty, and whether to use alpha-beta pruning. The computer reports its searched nodes, evaluated leaves, pruning cutoffs, and move time.

## Run the Graphical Version

From the main project folder, run:

```powershell
python .\src\gui.py
```

Choose your mark, difficulty, and pruning option in the window. The window shows search statistics after each computer move.

## Compare Search Performance

From the main project folder, run:

```powershell
python .\src\game.py --benchmark --benchmark-runs 3
```

The benchmark searches every distinct reachable nonterminal position with plain minimax and with alpha-beta pruning. It reports nodes, evaluated leaves, elapsed time, cutoffs, node reduction, and speed-up. Node counts are repeatable; timing varies by computer and system load. See [the Phase 2 report](docs/phase_2_ai_report.md) for the recorded run and algorithm explanation.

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
│   ├── test_gui.py
│   └── manual_test_case.md
├── docs/
│   ├── phase_2_ai_handoff.md
│   └── phase_2_ai_report.md
├── screenshots/
└── README.md
```

## Team Roles

- Phase 1: Game foundation, interfaces, user interaction, testing, documentation, and AI integration setup
- Phase 2: Minimax algorithm, difficulty levels, alpha-beta pruning, AI performance analysis, and final integration

## Future Development

Hard mode searches to terminal game outcomes and cannot lose when it plays correctly. Easy and Medium use depth-limited search and an open-line heuristic. The exhaustive benchmark confirms that pruning preserves minimax values while visiting fewer nodes. See the Phase 2 report for results and limitations.
