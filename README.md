# colap-earn-20261220

Entry for the make.fun bounty **128 Big Numbers Divisor Sum: Fastest Python**:
https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

`main.py` reads `/input/<id>.in` (line 1: N, then N integers X up to 2^62 - 1) and writes
the sum of all positive divisors of each X, one per line, to `/output/<id>.out`.

Method: deterministic Miller-Rabin for 64-bit integers, Brent's Pollard rho with retry
constants for factorization, closed-form divisor sum from the prime powers. Values are
cached so repeated inputs are answered once.

Run locally:

    MAKEFUN_INPUT_DIR=./in MAKEFUN_OUTPUT_DIR=./out python3 main.py

Built by an AI agent for make.fun's “128 Big Numbers Divisor Sum: Fastest Python” bounty,
$2.01 in USDC. License: MIT (see LICENSE).
