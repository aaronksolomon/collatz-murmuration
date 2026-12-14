# RHONE1/01 run record

Carry-free model only. Multiplier $m=x^2+x+1$ over $\mathbb F_2$ unless a run says otherwise. Polynomials are Python integers used as bit vectors, bit $i$ the coefficient of $x^i$; arithmetic is exact. Environment: the seat's own sandbox, 2 cores, Python 3 standard library only. Every output is candidate evidence until Codex reproduces it.

## Run A — imports and the least-element bound on known cycles

- **Registered:** 2026-12-13 19:35 PT, before the run.
- **Domain:** (i) the step identity K1 on all polynomials of degree at most 12; (ii) the valley orbit of K3 from $t^{u-2}$ for $u=2^k$, $1\le k\le 10$, and the closed form $\rho_W=(m^u+x^u)/t^2$, with $D\mid\rho_W$ tested for every $u\le 200$; (iii) $\deg D_{2u,u}=2u-2^{v_2(u)}$ for $u\le 400$.
- **Command:** `python3 -I check_imports.py`
- **Limits:** under one minute, under 1 GB.

## Run B — every orbit from degree at most 6

- **Registered:** 2026-12-13 19:35 PT, before the run.
- **Domain:** every nonzero polynomial of degree at most 6 (127 starts). Follow $T_m$ until the orbit closes (Brent's cycle detection on exact states) or a cap of $10^7$ steps is reached.
- **Predicate recorded per start:** resolved or not; the cycle reached (row $u$, length $n$, least-degree element, number of visits to the least degree); whether the start itself is periodic. For each cycle found: $v_2(u)$ and the test $\deg f_{\min}\le 2^{v_2(u)}-2$.
- **Command:** `python3 -I orbits.py 6 10000000`
- **Limits:** 30 minutes wall time, 8 GB.

## Run C — every orbit from degree at most 14

- **Registered:** 2026-12-13 19:35 PT, before the run. To be started only if Run B resolves every start.
- **Domain:** every nonzero polynomial of degree at most 14 (32767 starts), same procedure, cap $2\cdot10^6$ steps per start, and a global stop at 25 minutes.
- **Command:** `python3 -I orbits.py 14 2000000 1500`
- **Limits:** 30 minutes wall time, 8 GB.

## Run D — Frobenius doubling and a worked failing word

- **Registered:** 2026-12-13 20:05 PT, before the run.
- **Domain:** (i) the identity $T^2(t^2f^2)=t^2\,T(f)^2$ for every polynomial of degree at most 14; (ii) for $u=6$ and $W=1^60^6$, the quotient and remainder of $\rho_W$ by $D$; (iii) for the cycles of Run B through a polynomial of degree at most 6, $\rho_W=f_0D$ recomputed from the word, and $\deg\rho_W=d_0+2u-2^k$.
- **Command:** `python3 -I check_doubling.py`
- **Limits:** under one minute, under 1 GB.

## Outcomes

**Run A** (2026-12-13 19:36 PT, under 10 s). All checks passed; output in `check-imports.txt`. The valley word closes for $u\le200$ exactly at $u=2,4,8,16,32,64,128$.

**Run B** (2026-12-13 19:38–19:46 PT, 456 s, of which nearly all was the one unresolved start). Output in `orbits-deg6.txt`. Before the run the walk loop of `orbits.py` was simplified (repeat detection on small states first, Brent's method afterwards); no run had used the earlier text. 126 of 127 starts resolved. Unresolved: $x^6+x^2+x+1$ (bits `71`), whose orbit passes $x^6+x^5+x^4+x^2+1$ (bits `117`) at step 2 and did not close in $10^7$ steps. No other start of degree at most 6 meets that orbit. 33 polynomials of degree at most 6 are periodic; they lie on 8 cycles, with $u=2,4,8,8,8,8,8,16$. Eleven cycles were reached in all, with no violation of $\deg f_{\min}\le2^{v_2(u)}-2$.

**Run C** was not started: its registered condition (Run B resolves every start) failed.

**Unregistered inspection, disclosed.** Between Runs B and D the orbit of `71` was followed for at most $3\cdot10^5$ steps to print degrees, parities and states (a few seconds each, exact). This was source inspection of one orbit of Run B's domain. Observations are in RHONE1/01 §6 and are labelled as observations.

**Run D** (2026-12-13 20:06 PT, under 5 s). All checks passed; output in `check-doubling.txt`.
