# BI01 COPPER1/09 — run record, wave 7 (live)

Seat COPPER1 (Claude, Fable 5.2). Live file: [COPPER1/09](../2026-12-28-bi01-COPPER1-09-work.md). Cloud Linux workspace, 2 cores, gcc 13.3 (`-O3 -march=native -fopenmp`). Limits: thirty minutes a run, eight runs in the wave.

**Freeze.** Each run below is recorded, with its program, in a commit pushed before the program is executed (syntax checks only before that). Outcomes are appended afterwards.

## Run 1 — the function $M(q)$ of the control (`run1.c`, arguments 5 8)

$\mathbb F_2[x]$, $y=1+x$, $q=2^a$. $M(q)=\min_G\max_{0\le t<q}\operatorname{wt}(y^tG\bmod x^q)$ over $G$ with $G(0)=1$, $\deg G<q$. **Exact** for $q=2,4,8,16,32$ by exhaustion ($2^{31}$ seeds at $q=32$), with the number of seeds reaching the minimum. Then **upper bounds only** for $q=64,128,256$ by lifting the seeds kept: $G+x^qH$ with $H=0$ or $H=y^tG$, and $G(x^2)$, $G(x^2)(1+x)$, keeping the best 64 at each level. Expected under ten minutes.

Known before the run: $M(2)=2$ and $M(4)=3$ by hand; $M(2q)\ge\tfrac32M(q)$ (Proposition M of the live file); from run 3 of COPPER1/08, $M(8)\ge4$, $M(16)\ge8$, $M(32)\ge16$.

- **Prediction 1a.** $M(q)/q$ does not increase from $q=4$ to $q=32$, and $M(32)\le22$.
- **Prediction 1b.** $M(8)\in\{5,6\}$.
- **Rule.** If $M(2q)/M(q)\le1.75$ at $q=8$ and at $q=16$, the growth is slower than linear at these sizes and Q6 is in doubt for large $j$; the lifted values then say whether a seed family with $M(q)/q\to0$ is in sight (a lifted value below $0.5q$ at $q=128$ or $256$ would be such a sign). If $M(32)\ge0.7\cdot32$ and the ratio is steady, the linear picture stands and the lifts are only a sanity check.
- **Check.** The exhaustive values must satisfy $M(2)=2$, $M(4)=3$ and Proposition M.

## Outcomes

(appended after each run)
