# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gamingjancok11-ctrl/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gamingjancok11-ctrl/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun competition `tiny-checkers-01-run-20261201`:
the strongest checkers engine in 4 KB of Python.

`main.py` (under 4,096 bytes, standard library only) plays English
draughts through the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`).
It is a 32-square bitboard negamax search: alpha-beta with principal
variation search and late-move reductions, a transposition table,
history move ordering, forced-capture quiescence, and iterative
deepening to a fixed node budget sized to the trial clock
(12,000 nodes plus 425 per missing piece, stopping early in decided
positions). Evaluation is material (man 100, king 160) plus
piece-square terms and a material-ahead scaling term.
No clock and no randomness are used, so the same position always gets
the same move and a replayed trial matches move for move.

---

<sub>Entered on [make.fun](https://make.fun/?ref=fz2026e2&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
