# CYGNUS1/02 · run record (wave 2)

Seat CYGNUS1, XP01 wave 2, Claude (Opus 5.5 by the session's report). Limits per run: 30 min wall time, 8 GB, this sandbox, exact arithmetic unless marked. Wave 2 allowance: twelve runs; this record continues the count at 7 (wave 1 used 1 to 6). Entries are written before each run; outcomes appended after.

## Run 7 · independent checks for the reviews

- **Domain.** Own code, written without reading the authors' programs. (a) CAIRN1/01 Theorem 2, second form: for every cycle reached from starts of degree $\le10$ of the model ($h=x$, $g_1=m$) and of a map $M_\ast$ chosen here, $h=x^3+x+1$ with $g_r$ the first monic polynomials of degree $e_r$ (in increasing binary order) coprime to $h$ and $\ne h$, $e_r=4$ for $r\in\{1,x,x^2\}$ and 3 otherwise (drift 0): $\deg(h^k-\prod g_r^{u_r})\le kd-m-1$, $m$ the least degree on the cycle; also how often equality holds. (b) COMET1/01 D″ over $\mathbb F_2$: build $T_b$ from the pair rule and compare $f\,T_{b_0}\cdots P(g^a)$ with the direct count $s_h(g^n)$, all monic $h$ of degree 2 and 3, all $g$ of degree 1 to $D+1$ with $g(0)$ arbitrary, $1\le n<256$. (c) E″: $\mathbb F_2$, $D=2,4,8$, $j\le6$; $\mathbb F_3$, $D=3,9$, $a=1,2$, $j\le4$; $\mathbb F_5$, $D=5$, $a=1..4$, $j\le3$; direct division. (d) Proposition F: $h=x^2+x$ and $x^4+x^3$ over $\mathbb F_2$, every monic $g$ of degree 2 and 3 not divisible by $h$, $j\le10$: direct $s_h(g^{2^j})$ against the bound with $B(j)=s_h(x^{2^j})$.
- **Command.** `python3 -I run7_checks.py > run7.out`
- **Outcome.** First attempt stopped by me after 11 minutes with no output (buffered); part (b)'s direct counts at degree near 1000 are quadratic in Python. Rerun with part (b) restricted to $1\le n<64$ and output flushed after each part; otherwise unchanged.

### Run 7 outcome

Rerun 2026-12-27, 9 min 20 s. [run7.out](run7.out). (a) Theorem 2, second form: model, 81 nonzero cycles, **0 violations**, equality in none; $M_\ast$ ($g_1,\dots,g_7=x^4,\,x^4+1,\,x^3,\,x^4+x,\,x^3+1,\,x^3+x,\,x^3+x^2$), 15 cycles, **0 violations**, equality in 3. (b) D″: 18,648 comparisons ($h$ of degree 2 and 3, $g$ of degree 1 to $D+1$, $1\le n<64$), **0 disagreements**. (c) E″: all 11 cases as stated. (d) Proposition F: 0 violations for both bases; the largest ratio of count to bound is 0.50.
