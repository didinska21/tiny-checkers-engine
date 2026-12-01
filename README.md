# tiny-checkers-engine

A compact, deterministic English draughts engine with forced-capture move generation, iterative deepening, and bounded alpha-beta search.

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/didinska21/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/didinska21/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## How it plays

The engine parses each served position, generates compulsory captures and complete multi-jumps, and searches legal moves with deterministic tie-breaking. Its fixed node budgets vary by opponent rating while staying independent of wall-clock time.

## Size

The complete engine is kept under the competition's 4 KB `main.py` limit; the repository also stays under the 8 KB snapshot limit.
