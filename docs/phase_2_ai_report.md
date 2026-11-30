# Phase 2: Minimax AI for Tic-Tac-Toe

## Goal

Phase 2 replaces the first-empty-square computer move with adversarial search. The same AI code powers the terminal and Tkinter interfaces. Each interface supplies the board, difficulty, AI mark, and pruning choice; the AI returns a legal square without placing a mark itself.

## Minimax

Minimax assumes both players choose moves that help themselves. The AI is the maximizing player and selects the highest score. The human is the minimizing player and selects the lowest score from the AI's point of view.

The search uses these scores:

- AI win: `100 - depth`, so a faster win scores more.
- Human win: `-100 + depth`, so the AI delays an unavoidable loss.
- Draw: `0`.
- Depth-limited position: an open-line heuristic adds points for lines the AI can complete and subtracts points for lines the human can complete. Two marks in an uncontested line count more than one.

Simplified pseudocode:

```text
MINIMAX(board, player_to_move, depth, alpha, beta):
    if board is a win or draw:
        return terminal score
    if depth limit reached:
        return open-line heuristic

    if player_to_move is AI:
        value = -infinity
        for each empty square:
            value = max(value, MINIMAX(result, human, depth + 1))
            alpha = max(alpha, value)
    else:
        value = +infinity
        for each empty square:
            value = min(value, MINIMAX(result, AI, depth + 1))
            beta = min(beta, value)

    if alpha >= beta:
        stop searching this branch
    return value
```

The search temporarily places each candidate mark and restores the square before returning. The interface applies the chosen move afterward. `get_ai_move(board, difficulty, ai_mark, use_alpha_beta, stats)` returns only the position; `stats` is optional and receives node, leaf, cutoff, and elapsed-time information.

## Difficulty

Depth counts the AI's candidate move as the first ply.

| Level | Depth | Search behavior |
|---|---:|---|
| Easy | 2 plies | AI move and the human's reply |
| Medium | 4 plies | Two moves from each player |
| Hard | Full game | Searches to a win, loss, or draw |

Easy and Medium evaluate the board with the open-line heuristic when the depth limit is reached. Hard does not use the heuristic because it searches to terminal outcomes. Since Tic-Tac-Toe is a solved draw with optimal play, Hard cannot lose when it receives a legal position and plays correctly.

## Alpha-beta pruning

Alpha-beta keeps the same minimax result while skipping branches that cannot change a decision already made higher in the tree. `alpha` records the best score the AI can guarantee; `beta` records the best score the human can force. When `alpha >= beta`, the remaining moves in that branch are unnecessary. The terminal prompt and GUI checkbox let a player turn pruning on or off.

## Performance analysis

Run the benchmark from the project folder:

```powershell
python .\src\game.py --benchmark --benchmark-runs 3
```

The benchmark visits every distinct reachable nonterminal board/turn position, then searches to the end of the game. It performs one warm-up pass per method and times the requested number of measured passes. Node counts include the starting position and all searched descendants. Leaves are terminal or depth-limit positions; a cutoff is a node where alpha-beta stops exploring the remaining moves.

Recorded run: Python 3.14.7, November 30, 2026, one measured pass per method after warm-up.

| Measure, per full pass | Minimax | Minimax + alpha-beta |
|---|---:|---:|
| Reachable nonterminal starting positions | 4,520 | 4,520 |
| Nodes searched | 2,125,535 | 309,653 |
| Evaluated leaves | 986,538 | 129,035 |
| Elapsed time | 3,730.02 ms | 599.48 ms |
| Pruning cutoffs | 0 | 98,879 |

**Node reduction:** 85.4%.  
**Observed speed-up:** 6.22×.  
**Minimax values matched for every position:** yes.

The node counts are repeatable for the same code and move order. Elapsed time depends on the computer and background activity; use several runs for a steadier time estimate.

## Integration and verification

The terminal game asks for the player's mark, difficulty, and pruning setting. The GUI offers the same options. Both pass the AI's mark explicitly, including when the computer moves first as X. Both display the search statistics after an AI move. The shared AI is in `src/game.py`; the interfaces retain their board placement, turn, win/draw, restart, and replay behavior.

Verification completed:

- 15 automated tests pass, including a GUI computer-turn handler check.
- Tests cover immediate wins, blocking a threat, legal moves, unchanged boards, difficulty depths, search counters, and equality of pruned and unpruned minimax values.
- An exhaustive game-tree check tried every legal human move sequence against Hard mode, with the AI playing as both X and O; the human could not force a win.
- The full benchmark compared search values on all 4,520 reachable nonterminal positions.
- Both interface modules compile and import; the GUI computer-turn handler was exercised with the shared AI and search statistics.

## Limits

Easy and Medium are intentionally limited and can make mistakes beyond their search horizon. Hard is optimal for standard 3×3 Tic-Tac-Toe, but the search and scoring are specific to this game's rules. Alpha-beta's speed gain depends on move order and position; it reduces work without changing the search value.
