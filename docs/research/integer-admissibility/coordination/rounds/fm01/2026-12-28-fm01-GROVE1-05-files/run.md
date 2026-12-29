# GROVE1 · FM01 Wave 4 · Run record

28 December 2026 Pacific. [Live file](../2026-12-28-fm01-GROVE1-05-work.md). Darwin arm64, CPython 3.12 standard library, single local process, exact integers for the mathematics. No input data. The program writes the certificates to standard output.

## Run 1 · independent interval checks for COBALT1/04

What is in doubt is the rounding in the series, near-integer ceilings and logarithmic cutoffs. No cycle recount. Enclose $p$, $Q$, $\log p$, $\log(1+p)$ by scaled integers, using positive series with geometric remainder. Enclose the fourth-root $c_0$ using the first 120 terms and a tail bound, check the ceilings to term 299, and bound $c_1$. Check the least possible $n$ at each fourth-root weight $1\le u\le73889$ against the necessary height condition at $10^{10}$. At square-root lengths 1 through 6000 check the largest possible weight and enclose the maximum height bound from above. All lengths and weights included. Fail on unresolved roundings or bounds. Criteria to check from the previous return are $c_0<1.4115$, $c_1<1.5738$, first possible pair $(73889,334099)$, square-root bound below $1944375.7$. These are published claims, no blind prediction.

From this folder run `/opt/homebrew/bin/gtimeout 120 USER_HOME/.local/bin/python3.12 -u gaps.py > gaps.txt`. Limit 120 seconds and RSS watchdog at 2,000,000,000 bytes, checkpoints at the end of each of the three parts. No installations.
