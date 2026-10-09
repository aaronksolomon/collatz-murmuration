# FALCON13/01 — bounded supporting verification prerecord

Date: 2026-10-09, America/Los_Angeles. Owner FALCON13. Active CR13.
Status: **preregistered before execution**; this file will receive the exact outcomes, environment and code afterwards.

## Mathematical objects and predicates

For rows (u,n) with (D=2^n-3^u>0), (0<z=n-u<u), and canonical exponent words (e_t\ge1) satisfying
(E_t=\sum_{j<t}e_j\le m_t=\lfloor tn/u\rfloor), compute:
- (M=\sum_{t<u}2^{m_t}3^{u-1-t}/D), canonical root upper bound (U=2M);
- prefix (s) forward congruence (3^s x+A_s\equiv2^{E_s}\pmod{2^{E_s+1}}), with (A_s=\sum_{j<s}3^{s-1-j}2^{E_j});
- suffix (t) backward congruence (2^{F_t}x\equiv B_t\pmod{3^t}), where (F_t=\sum_{h=1}^t f_h), (f_h=e_{u-h}), (B_1=1), (B_h=2^{f_h}B_{h-1}+3^{h-1});
- CRT root residue (r\pmod{W}), (W=2^{E_s+1}3^t); certificate (W>U) and (r=0) or (r\ge U);
- exact endpoint comparison (D\mid\rho(e)), and exact exponent-gap gcd (a=\gcd(e_t-1)) (zeros ignored by gcd).

## Preregistered bounded execution

Use one Python 3 stdlib-only inline script on local kernel/container (no Git program mutation, no network, no packages or external calls).
1. Check three hand-constructed anchors: (u=6,n=10,e=(1,2,1,2,1,3),(1,1,2,2,1,3)) with (s=t=1); (u=5,n=8,e=(1,1,2,2,2)), (s=t=2). Verify legality, gcd=1, CRT residue, (U), and endpoint fraction.
2. Optional deterministic finite witness discovery over (4\le u\le10), (u<n<2u) and (D>0), accepting prime (D) only via exact trial division; enumerate all legal compositions (e_t\ge1), and (s,t\in\{1,2,3\}) with (s+t<u). Seek the first row / boundary code with at least two distinct legal exact-gcd-1 words, CRT certificate (W>U) and (r\notin(0,U)), and report (or report none).
3. Check the algebraic Mersenne absorption claim only on the explicit illustrative row (a=3,u=12,k=3,n=21) with (Q=7), and on a few odd/even (a\le9), (u\le24); numerical checks are illustrative, not proof.

Execution ceiling: under 1 million legal words and fewer than 10 million simple integer arithmetic operations; if exceeded, abort and report truncated. No asymptotic or large search. Preserve finite outputs inline in this run record and findings in owned work. Independent review is still required for any promoted theorem.

