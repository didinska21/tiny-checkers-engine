# tiny-checkers-engine

A compact, deterministic English draughts engine with forced-capture move generation, iterative deepening, and bounded alpha-beta search.

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/didinska21/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/didinska21/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## Design

The board has 32 playable squares. Captures are compulsory, and capture moves include complete multi-jump sequences.

Iterative deepening searches progressively deeper using principal variation search (PVS) and alpha-beta pruning. Late move reductions (LMR) spend less search depth on later moves. Killer and history move ordering bring promising moves forward. A transposition table stores best moves from previously searched positions for move ordering. Quiescence search follows forced captures to avoid evaluating an unfinished exchange.

Fixed node budgets are tiered by opponent rating: 4000, 6000, 9000, or 12000 nodes. Ties are broken deterministically by move string. The engine uses no clock and no randomness.

## Measured locally

Results from full practice trials against the real local environment:

| Trial | Elo | Wins | Draws | Losses | Games |
| --- | --- | --- | --- | --- | --- |
| trial-0 | 898 | 3 | 15 | 6 | 24 |
| trial-1 | 826 | 3 | 13 | 8 | 24 |

On trial-0, total thinking time was 168 seconds of the 360-second trial clock. The slowest single move was 523 ms. There were zero illegal-move refusals, and replays were deterministic.

## Size

The complete engine is kept under the competition's 4 KB `main.py` limit; the repository also stays under the 8 KB snapshot limit.
