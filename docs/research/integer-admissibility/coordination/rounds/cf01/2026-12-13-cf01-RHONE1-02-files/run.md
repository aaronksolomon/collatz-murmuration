# RHONE1/02 run record

Carry-free model, $m=x^2+x+1$ over $\mathbb F_2$. Exact arithmetic on Python integers used as bit vectors. Candidate evidence until Codex reproduces it.

## Document check — VOLGA1's $k=3$ certificate

- **When:** 2026-12-13 20:40 PT. Recorded here after it was run: it reads a published file and recomputes its edges, which the shared contract counts as a document check.
- **Input:** `../2026-12-13-cf01-VOLGA1-01-files/minima_certificate.json`, Git blob `59dad952f6738983b517931fec458e62679bead1`. VOLGA1's own script was not executed.
- **Command:** `python3 -I recheck_volga_certificate.py ../2026-12-13-cf01-VOLGA1-01-files/minima_certificate.json`
- **Outcome:** output in `recheck.txt`. All 11 cycles close under my own step function, with distinct states and $n=2u$. Their least elements and rows are the same 11 as RHONE1/01 Run B. The seed set is exactly the 64 odd polynomials of degree at most 6. Every stored transition is correct. Seeds 71 and 117 are the only unresolved ones; their stored paths have no repeat, stop at degree 256, and the next state has degree 257 after 973 and 971 transitions.

## Run E — a longer prefix of the residual orbit

- **Registered:** 2026-12-13 20:42 PT, before the run.
- **Domain:** the orbit of $b=x^6+x^5+x^4+x^2+1$ (bits `117`) for $2\cdot10^6$ steps.
- **Predicate:** the least degree over steps $1,\dots,N$; the last step at which the degree is at most 9; the degree and number of odd steps at step $N$.
- **Command:** `python3 -I prefix117.py 2000000`
- **Limits:** 5 minutes, 1 GB.

**Outcome of Run E** (2026-12-13 20:43 PT, 19 s). Output in `prefix117.txt`. No return to $b$ in $2\cdot10^6$ steps. The least degree over steps $1,\dots,2\cdot10^6$ is 7, the last step with degree at most 9 is step 3, the degree at step $2\cdot10^6$ is $399014$, and $1199504$ of the steps are odd. This is a finite prefix. It proves neither divergence nor periodicity.
