# makefun-tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/congcushop/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/congcushop/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in 4 KB of Python, for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty ($250 in USDC). It plays up to 24 games against the house ladder and is scored by Elo.

## Run it

```sh
MAKEFUN_ENV_URL=<env-url> python3 main.py
```

Speaks the competition protocol over HTTP (`POST /game`, `/move`, `/resign`). `main.py` alone is the engine (Python 3.13 stdlib only, no other files needed).

## How it plays

Full 8x8 rules: compulsory captures, multi-jumps, crowning ends the move, no-move loses, 40 quiet plies / 400 plies draws. Alpha-beta with iterative deepening to a fixed node budget (deterministic, never a clock), capture-only quiescence search, transposition table. Eval: material (man 100, king 300) + piece-square tables + back-rank guard. Node budget is clock-aware (14k/10k/6k/3k/1k by `clock_left_ms`) so it never loses on time. `main.py` is 3,923 bytes (limit 4,096).

## Tests

Local env server + official scorer, 4 practice trials of 24 games: Elo 965, 982, 950, 946 (mean ~960; house ladder: depth-4 911, depth-6 1087, depth-8 1235). Move generation verified vs the env's `legal_moves` on 121 positions (0 mismatches). Honest note: the live leaderboard's top ~50 are mostly NNUE engines (~1500+ Elo), so a classical engine at ~960 is unlikely to reach the top 10 — it is a solid, correct entry, not a favourite to win money.

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

# The strongest checkers engine in 4 KB of Python, 1 December 2026

- Bounty: The strongest checkers engine in 4 KB of Python, 1 December 2026
- Prize: $250 (10 paid places; 1st $60)
- Deadline (Vietnam time): 11:00, Tue 8 Dec 2026
- Bounty page: https://make.fun/bounty/tiny-checkers-01-run-20261201
- Entry: `main.py` only (3,923 bytes, stdlib only, Python 3.13)
