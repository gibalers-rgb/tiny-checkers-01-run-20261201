# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gibalers-rgb/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gibalers-rgb/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine for make.fun's tiny-checkers-01 bounty:
8x8 English draughts, negamax alpha-beta with quiescence on forced
captures, iterative deepening to a fixed node budget, transposition
table, killer + history move ordering, and a material + piece-square
evaluation (advancement, back-rank guard, king centralisation).
Deterministic: fixed node count, no clock, no unseeded randomness, so
a replay reproduces every move.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

## Rules it plays

Compulsory capture (free choice among captures), multi-jumps continue
with the same piece, crowning ends the move, a side with no legal move
loses. Moves are the squares the piece stands on in turn (`c3d4`,
`a3c5e7`).

## Local trials (kit env server, practice trial-0, official scorer)

- v2 (20k nodes): 4W 14D 6L, Elo 1047, clock 114 s
- v3 (+killer/history, 40k nodes): 2W 18D 4L, Elo 1057, clock 319 s
- v4 (+repetition-as-draw, 20k/45k nodes): 6W 12D 6L, Elo 1114
- v5 (+contempt on repeats): 2W 19D 3L, Elo 1079 — reverted, worse
- Golfed (v4, 20k/45k nodes): 3W 18D 3L, Elo 1135, clock 339 s
- Golfed (v4, 15k/35k nodes): 1W 18D 5L, Elo 1046, clock 311 s

Move generation was checked against the env referee's legal_moves on
100+ positions (0 mismatches), and apply/undo round-trips verified.
