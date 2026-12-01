# Tiny Checkers — a deep-search draughts engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/vanity115/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/vanity115/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine that fits in a single `main.py` of at most 4,096 bytes
(Python 3.13, standard library only) and plays the make.fun house ladder over the env API.

How it plays:

- **Search.** Negamax alpha-beta with iterative deepening under a fixed node budget —
  never a clock, so every replay plays the same moves. Captures are compulsory and
  forced, so capture moves do not consume depth: every tactical shot is searched to
  the end of the exchange. A transposition table, capture ordering by victim value
  and killer moves keep the tree narrow.
- **Evaluation.** Material (man 100, king 300) plus piece-square terms: advancement,
  centre control, back-rank guard, crowning approach, and a king centrality table —
  all from the same tables the move generator uses.
- **Rules.** Exactly the contest's: compulsory capture with free choice, multi-jumps
  must complete, crowning ends the move, no legal move loses, 40 plies without a
  capture and 400 plies overall draw.

The engine talks to the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and
plays lone legal moves at once.
