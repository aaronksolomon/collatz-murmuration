# CE-01 Exceptional-Head Certificate

Date: 2026-09-21. Status: independently replayed exact certificate.

This is the portable proof certificate for the finite obligation in
`TRA-S128`. The tracked [JSON certificate](../../../../../../data/ce01-head-cert.json)
contains all 32 first-prefix witnesses. Verify it with:

```bash
.venv/bin/python tools/check_ce01_certificate.py data/ce01-head-cert.json
```

Let

```math
e=\frac{5969\,2^{67}-1568693}{7153},\qquad
x_i=e+i2^{70}\quad(0\le i<32).
```

Exact integer division gives $0<e<2^{70}$, so these are exactly the members
of the residue class $e\pmod {2^{70}}$ below $2^{75}$. For each root, the
checker independently iterates the accelerated Collatz step, counts odd
inputs $A_N$, and verifies that the recorded pair is the *first* $N$ with
$65A_N-41N\le0$.

| $i$ | $N$ | $A_N$ | $65A_N-41N$ |
|---:|---:|---:|---:|
| 0 | 72 | 45 | -27 |
| 1 | 78 | 49 | -13 |
| 2 | 73 | 46 | -3 |
| 3 | 73 | 46 | -3 |
| 4 | 72 | 45 | -27 |
| 5 | 75 | 47 | -20 |
| 6 | 83 | 52 | -23 |
| 7 | 80 | 50 | -30 |
| 8 | 72 | 45 | -27 |
| 9 | 99 | 62 | -29 |
| 10 | 73 | 46 | -3 |
| 11 | 73 | 46 | -3 |
| 12 | 72 | 45 | -27 |
| 13 | 78 | 49 | -13 |
| 14 | 97 | 61 | -12 |
| 15 | 81 | 51 | -6 |
| 16 | 72 | 45 | -27 |
| 17 | 78 | 49 | -13 |
| 18 | 73 | 46 | -3 |
| 19 | 73 | 46 | -3 |
| 20 | 72 | 45 | -27 |
| 21 | 97 | 61 | -12 |
| 22 | 75 | 47 | -20 |
| 23 | 91 | 57 | -26 |
| 24 | 72 | 45 | -27 |
| 25 | 86 | 54 | -16 |
| 26 | 73 | 46 | -3 |
| 27 | 73 | 46 | -3 |
| 28 | 72 | 45 | -27 |
| 29 | 89 | 56 | -9 |
| 30 | 92 | 58 | -2 |
| 31 | 75 | 47 | -20 |

The replay uses 2,514 transitions. Its scope is only this finite progression;
the analytic reduction from the legal head class is proved in `TRA-S128`.
