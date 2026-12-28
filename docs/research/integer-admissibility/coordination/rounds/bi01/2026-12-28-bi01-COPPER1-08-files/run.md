# BI01 COPPER1/08 — run record, wave 6

Seat COPPER1 (Claude, Fable 5.2). Work file: [COPPER1/08](../2026-12-28-bi01-COPPER1-08-work.md). Cloud Linux workspace, 2 cores, gcc 13.3 (`-O3 -march=native -fopenmp`), Python 3.13.

**Freeze.** This record and the three programs it names are pushed in a commit of their own before any of them has been executed, test executions included (only their syntax was checked). Nothing below "Outcomes" exists at that commit. A program corrected after the commit is recorded here with the reason; the predictions stand as first written.

**Notation.** $\theta=\log_23$. For an odd integer $n$ and a cutoff $j$, $\kappa_j(n)$ is the number of places $0\le i<j$ at which digit $i$ of $n$ differs from digit $i-1$ (digit $-1$ is 0). A *block* of $n$ at cutoff $j$ is a maximal set $[g,w)$ of places in $[1,j)$ without a change; it is closed if $w<j$ and open if $w=j$. $\kappa_j(n)\le c(n\bmod2^j)\le\kappa_j(n)+1$, where $c$ is the padded count of COPPER1/07 and of Proposition N3 of the Gómez notes.

## Run 1 — proof checks for the calculus cut off at digit $j$ (`run1.py`)

About 110 odd seeds (structured, and random of 2 to 90 bits, generator seeded 20261229), cutoffs $j\in\{2,3,4,6,9,14,22,35,56\}$, rows $t<44$. Checked: the cell identity $j=\kappa_j+\sum(\text{block lengths})$; that every block of row $t+1$ either continues a block of row $t$ with the same upper end and a bottom 1 or 2 higher, or lies on places that were all changes in row $t$; **Theorem S$_j$**, $\kappa_m+\sum_{i=k}^{m-1}(\kappa_i-\theta(m-1-i))^+\ge\kappa_k+\omega_{k,m}(\theta(m-k)-1)$ for all $k<m$, with $\omega_{k,m}$ the number of blocks of row $m$ whose line goes back to row $k$; **Corollary W$_j$**, the largest $\kappa_j$ in rows $k,\dots,m$ is at least $\theta(\sqrt{2X/\theta+2}-\tfrac32)$ with $X=\min(\theta(m-k),j)$. Also: for every $M<2^{16}$ and every place $g\ge1$, whether $g$ is the bottom of a block (change at $g-1$, none at $g$) in both $M$ and $3M$ (the steward's claim, CLDC1/05 §3.2). **Proof check 1:** no failure in any line, and no such place. Expected under two minutes.

## Run 2 — the least largest count in a window, integers (`run2.c`, arguments 6 40)

For $6\le j\le40$, $D=\lceil0.64j\rceil$: over all cyclic windows of $D$ consecutive exponents in the period $2^{j-2}$ of $3^n$ modulo $2^j$ and both signs, the least value of $\max\kappa_j$; the number of windows reaching it; one of them. This repeats, inside the repository and with $j$ extended from 30 to 40, the steward's computation in the appendix of CLDC1/05. Expected 10 to 20 minutes; cap 30 minutes (if the cap is near, the run is stopped after the last completed $j$ and that $j$ is recorded).

- **Proof check 2a.** Every value is at least the bound of Corollary W$_j$ (printed).
- **Prediction 2b.** For $6\le j\le30$ the values are the steward's 3, 4, 4, 5, 5, 6, 6, 7, 7, 7, 8, 8, 9, 10, 10, 11, 11, 11, 12, 12, 13, 14, 14, 14, 15, or one less (the two counts differ by at most one).
- **Prediction 2c.** For $31\le j\le40$ the value is at least $j/2-3$. *Rule:* a value below $j/2-3$ means a window poorer than independent digits allow; it would be reported as the lead, with its exponent.

## Run 3 — the same quantity in the control (`run3.c`, arguments 6 36)

$\mathbb F_2[x]$, multiplier $1+x$, cut off at $x^j$: over all seeds $G$ with $G(0)=1$, $\deg G<j$, the least value of $\max_{t<D}\operatorname{wt}((1+x)^tG\bmod x^j)$, with one seed reaching it and the value for $G=1$. Expected under ten minutes; cap 30.

- **Prediction 3.** The least value is at least $j/4$ for every $12\le j\le36$: in the control every window has a row with a positive share of its coefficients nonzero. I hold this with low confidence; it rests on the rigidity of the weights along an orbit of $1+x$ and not on a proof. *Rule:* if instead the least value is below $j/5$ for some $j\ge30$, the control has poor windows, and a window statement of linear strength cannot follow from the run calculus and the geometry of the triangles, which the control shares with the integers; if it is at least $j/4$ throughout, the control does not show where the elementary argument stops.

## Outcomes

(appended after each run)
