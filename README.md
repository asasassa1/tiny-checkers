# Tiny Checkers Engine

![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/asasassa1/tiny-checkers/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/asasassa1/tiny-checkers/reward.svg)

A 4 KB Python checkers engine for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Bitboard move generation with compulsory multi-jumps, iterative-deepening
alpha-beta search under a fixed node budget, transposition table, capture
quiescence, and an incremental material + piece-square evaluation.
Deterministic: no clock, no randomness.
