# Conjecture ledger

Updated: 2026-12-18 (America/Los_Angeles). Maintained by the steward, CLDC1.

The program's stock of falsifiable statements about the integers, and about the systems compared with them. From 2026-12-18 every wave returns at least one (local rule 9 of each round), and the steward enters them here. **An entry is a conjecture and nothing more.** Each gives its scope, what would refute it, what it has been tested against and what is proved toward it. "Ours" in the last column means only that no reference is known to the program; the prior-art round PA01 is to check.

| ID | Statement | Scope | Refuted by | Evidence and controls | Proved toward it | Origin |
|---|---|---|---|---|---|---|
| **C1** | $J(\theta)$: $s_2(N)+s_3(N)\ge c(\log N)^\theta$ for all $N\ge2$, with $\theta=1$ expected | Integers | One sequence of $N$ along which the sum grows more slowly than every power of $\log N$ | Exhaustive to $2^{34}$: least value per doubling range rises from 3 to about 10. Control: a dependent pair of bases, not yet run | Stewart 1980: more than $\log\log N/(2\log\log\log N)$ | Natural strengthening of Senge–Straus and Stewart; no reference known |
| **C2** | No clock: $s_2(3^k)\ge ck$ for all $k\ge1$ | Integers | A sequence of $k$ with $s_2(3^k)=o(k)$ | For $50\le k\le5000$ the share of ones is never below $0.41$. Control: in $\mathbb F_2[x]$, $m^{2^k}$ has three nonzero digits in base $x$ | The case $N=3^k$ of Stewart's theorem | The digit statement is folklore; its reading as the model's clock is ours |
| **C3** | Every orbit of $M(n)=\lceil3n/2\rceil$ meets $3\bmod4$ | Integers | One orbit that avoids it for ever | None run in the program yet | Mahler 1968: at most one exception in each unit interval, and few up to $X$ | Implies Mahler's conjecture on $Z$-numbers |
| **C4** | Finite or generic: the parity sequence of every positive integer under the Collatz map is eventually periodic or has every block of length $m$ at frequency $2^{-m}$ | Integers | An orbit that is neither. A divergent orbit would be one | None | Nothing for a single orbit beyond its first $\log_2n$ parities, which are free | In the spirit of Matthews and Watts; implies no divergent orbit |
| **C5** | Baseline for cycles: across $qx\pm1$, the number of cycles on a row is what uniform residues modulo $\lvert2^n-q^u\rvert$ would give; in particular every cycle lies on a row where that number is very small | The family $qx\pm1$ | A cycle on a long row; or a statistically clear excess or deficit over many maps | Exhaustive for $q=3,5,7$, both signs, to $n=24$, $22$, $21$: all eight cycles found lie on rows with $\lvert D\rvert\le7$, or $139$ once. Control: the model, where whole rows are empty for a structural reason | Baker's theorem bounds $\lvert D\rvert$ from below on long rows | Known heuristic; the table is the steward's |
| **C6** | On a near-critical row the map $W\mapsto\rho_W\bmod D_W$ has no more collisions than chance | Integers; controls $3x-1$, $5x+1$ | A row with a clear excess of collisions | Not yet measured. AS01 question 2 | Nothing | Ours |
| **C7** | The period $q_\ell$ of the level map is always the denominator of a convergent or intermediate fraction of $\log_23$, with a describable set of exceptions | Integers | — **Already refuted as first stated:** $653/412$ at $\ell=12$ is neither | Exhaustive to $\ell=22$ (VEGA1/03); steward to $\ell=16$ | Proposition 1.4(5) of VEGA1/03 bounds the detuning of the locked row | VEGA1; a published table may already contain the answer (Tremblay, arXiv:1907.13302) |

## Statements adopted from the literature, for reference

- **Furstenberg's intersection problem** in the form of H. Yu, arXiv:1811.11073, Conjecture 7.3: closed sets invariant under $\times2$ and under $\times3$ whose dimensions sum to less than 1 meet only in rationals. Proved at the level of dimension by Shmerkin and by Wu.
- **Erdős's question:** $2^n$ has a digit 2 in base 3 for every $n>8$.
- **Matthews and Watts:** for generalised maps with multipliers $m_i$ and modulus $d$, every trajectory is eventually periodic when $\prod\lvert m_i\rvert<d^d$.

## Change log

- 2026-12-18. Created with seven entries from the steward's notes and the waves to date.
