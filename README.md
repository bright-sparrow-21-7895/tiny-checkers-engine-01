# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bright-sparrow-21-7895/tiny-checkers-engine-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bright-sparrow-21-7895/tiny-checkers-engine-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts (8x8 checkers) engine in at most 4,096 bytes of
Python for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).
`main.py` is the whole engine; it plays the trial's games through the
env at `MAKEFUN_ENV_URL` and exits when the trial is done.

## How it works

- **Bitboard core** — the 32 dark squares live in three integers
  (black, white, kings); step/jump tables are generated at start-up.
  Move generation implements the full rules: compulsory captures,
  forced multi-jumps with the same piece, crowning ends the move.
- **Search** — iterative-deepening alpha-beta with a transposition
  table, PVS, killer-free capture/crown move ordering, and capture
  extension past the depth limit (a leaf is never a position with a
  capture pending). The search runs to a fixed node budget per move
  (larger in the endgame), never to a clock, with no randomness, so a
  replayed trial plays the same moves.
- **Evaluation** — incremental, updated as moves are made: material
  (man 100, king 285), advancement and centre terms for men, a
  back-rank guard bonus, king centrality, and a trade bonus that
  rewards the side ahead in material as pieces come off.
- **Size** — the readable engine source is packed in `main.py` with
  zlib + base85 and unpacks itself at start-up; the file as committed
  is under the 4,096-byte cap, comments and unpacker included.
