# Manual Test Cases: AI Tic-Tac-Toe

## Purpose

This document records the manual tests used to confirm correct behavior in both the terminal and graphical versions of the Tic-Tac-Toe application.

## Terminal Version Tests

| Test ID | Feature Tested | Test Action | Expected Result | Status |
|---|---|---|---|---|
| MT-01 | Board display | Start the terminal version | A blank 3×3 board and numbered position guide appear | Pass |
| MT-02 | Human mark selection | Enter `X` | Human plays as X and takes the first turn | Pass |
| MT-03 | Human mark selection | Enter `O` | Computer plays as X and takes the first turn | Pass |
| MT-04 | Valid move | Enter an unused number from 1 to 9 | The correct mark appears in the selected square | Pass |
| MT-05 | Non-numeric input | Enter text such as `hello` | Program rejects the input and asks again | Pass |
| MT-06 | Out-of-range input | Enter `0` or `10` | Program rejects the input and asks for a number from 1 to 9 | Pass |
| MT-07 | Occupied square | Select a square that already contains X or O | Program rejects the move and preserves the current turn | Pass |
| MT-08 | Computer move | Complete a valid human move | Computer selects an available square automatically | Pass |
| MT-09 | Human win | Create a legal three-in-a-row position for the human | Program announces `You win!` and ends the game | Pass |
| MT-10 | Computer win | Allow the computer to create three in a row | Program announces `The computer wins!` and ends the game | Pass |
| MT-11 | Draw | Fill the board without either player creating three in a row | Program announces `The game is a draw!` | Pass |
| MT-12 | Replay | Enter `y` after a completed game | A fresh, empty board starts | Pass |
| MT-13 | Exit | Enter `n` after a completed game | Program displays a goodbye message and exits cleanly | Pass |
| MT-14 | Invalid replay input | Enter text other than `y` or `n` | Program asks the replay question again | Pass |

## Graphical Interface Tests

| Test ID | Feature Tested | Test Action | Expected Result | Status |
|---|---|---|---|---|
| GUI-01 | Interface launch | Run `python .\src\gui.py` | A clickable Tic-Tac-Toe window opens | Pass |
| GUI-02 | X selection | Choose X and start a new game | Human takes the first turn | Pass |
| GUI-03 | O selection | Choose O and start a new game | Computer takes the first turn as X | Pass |
| GUI-04 | Human move | Click an empty square | The human mark appears in the selected square | Pass |
| GUI-05 | Occupied square protection | Attempt to select a used square | The square cannot be selected again | Pass |
| GUI-06 | Computer response | Make a legal human move | Computer automatically makes a legal move | Pass |
| GUI-07 | Status feedback | Continue play during the game | The interface displays the current player or computer-thinking message | Pass |
| GUI-08 | Game completion | Complete a win or draw | The interface displays the correct result message | Pass |
| GUI-09 | Restart button | Click `Restart Game` | The board clears and a new game begins | Pass |

## Phase 2 AI Checks

| Check | Expected result | Result |
|---|---|---|
| AI wins immediately when a winning square is open | AI selects the winning square | Pass |
| AI faces an immediate human threat | AI blocks the threat | Pass |
| Alpha-beta is enabled or disabled | Both settings return the same minimax value | Pass |
| Hard AI plays against every legal human move sequence | Human cannot force a win, whether AI is X or O | Pass |
| Search statistics | AI reports nodes, leaves, cutoffs, and elapsed time | Pass |
| Board state after search | Original board remains unchanged until the interface places the AI mark | Pass |
| GUI computer-turn handler | Shared AI places X when the computer plays first and updates its search display | Pass |

The performance benchmark also compared both search methods over all 4,520 reachable nonterminal board/turn positions. It confirmed matching minimax values and an 85.4% reduction in nodes with alpha-beta pruning in the recorded run. See `docs/phase_2_ai_report.md` for the measurements.

## Automated Test Summary

The automated test suite was run using:

```powershell
python -m unittest discover -s tests -v
```

The test suite completed successfully with 15 tests passing and the final result:

```text
OK
```

The automated tests confirmed:

- Empty board creation
- Mark placement
- Player switching
- All eight winning combinations
- No false winner on a new board
- Draw detection
- Detection of a non-draw board
- Legal AI move selection without changing the board
- Immediate wins and defensive blocks
- Matching minimax values with and without alpha-beta pruning
- Hard-mode defense against every legal human play sequence
- Difficulty depth settings and search counters

## Screenshot Evidence

Screenshots were captured during development to document:

- The initial board display
- Input validation
- Alternating turns
- Win detection
- Draw detection
- The completed terminal game
- The graphical user interface in operation
