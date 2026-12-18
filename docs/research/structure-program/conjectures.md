# Conjecture ledger

Updated: 2026-12-18 (America/Los_Angeles). Maintained by the steward, CLDC1.

The program's stock of falsifiable statements about the integers, and about the systems compared with them. From 2026-12-18 every wave returns at least one (local rule 9 of each round), and the steward enters them here. **An entry is a conjecture and nothing more.** Each gives its scope, what would refute it, what it has been tested against and what is proved toward it. "No reference known" means only that; the prior-art round PA01 is to check. The entries were revised on 2026-12-18 after the independent review [GCR1/01](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-GCR1-01-rev.md) §7, whose dispositions are accepted throughout.

$s_b(N)$ is the number of nonzero digits of $N$ in base $b$; $D_b(N)$ the number of adjacent digit changes.

| ID | Statement | Scope | Refuted by | Evidence and controls | Proved toward it | Origin |
|---|---|---|---|---|---|---|
| **C1a** | Some positive exponent: there are $\theta>0$, $c>0$ with $s_2(N)+s_3(N)\ge c(\log N)^\theta$ for all $N\ge2$ | Integers | For every $\theta>0$, a sequence along which the ratio to $(\log N)^\theta$ tends to zero | Exhaustive to $2^{34}$: least value per doubling range rises from 3 to about 10. Dependent-base control not yet run | Stewart 1980, Theorem 1: more than $\log\log N/(2\log\log\log N)$ | Natural strengthening of Senge–Straus and Stewart; no reference known |
| **C1b** | Linear: $s_2(N)+s_3(N)\ge0.15\log_2N$ for all $N\ge2^{10}$ | Integers | One $N\ge2^{10}$ below the bound | Holds for every $N<2^{34}$ by the same computation (least ratio in a doubling range $0.24$, at $k=28$) | As C1a | The constant and threshold are frozen here so that the statement can fail |
| **C2** | $s_2(3^k)\ge0.3\,k$ for all $k\ge10$ | Integers | One such $k$ | For $50\le k\le5000$ the share of ones is never below $0.41$ of about $1.585k$ digits. Control: in $\mathbb F_2[x]$, $m^{2^k}$ has three nonzero digits | Stewart at $N=3^k$ excludes a bounded number of ones | Folklore. **It is the failure of one of three meanings of a clock**, and implies nothing proved about the other two (GCR1/01 §1) |
| **C3** | For every start $n_0\ge1$, the orbit of $M(n)=\lceil3n/2\rceil$ contains two consecutive odd terms; equivalently it meets $3\bmod4$ | Positive integers | One orbit with no two consecutive odd terms | Exact baseline: over a complete block of starts modulo $2^{L+1}$ exactly $F_{L+3}$ survive $L$ tests (steward, $L\le12$). No excess survival measured yet | Mahler 1968: at most one $Z$-number in each unit interval, few up to $X$ | Implies Mahler's conjecture. **Not equivalent to it:** the exact test for a $Z$-number is $H_i<1/2$ at every suffix (GCR1/01 §3.1) |
| **C4** | Every positive integer has an eventually periodic Collatz orbit. Equivalently: its parity sequence is eventually periodic or has every block of length $m$ at frequency $2^{-m}$ | Positive integers | A divergent orbit | None beyond the classical verifications | Nothing for a single orbit beyond its first $\log_2n$ parities | Classical. The second form is recorded because it has the shape of a rigidity statement; it is the same statement (GCR1/01 §7) |
| **C5** | Baseline for cycles. Population: primitive necklaces of $qx+r$, $r=\pm1$, on rows where the sign of $D$ gives positive cycles. Statistic: the number of cycles on a row against (necklaces)$/\lvert D\rvert$. Claim: no row with $n>24$ carries a cycle for $q\in\{3,5,7\}$ | The family $qx\pm1$ | A cycle on a row with $n>24$ for one of these maps | Exhaustive for $q=3,5,7$, both signs, to $n=24$, $22$, $21$: **nine** positive cycles, $1+3+3+1+1+0$, the trivial one included, on rows with $\lvert D\rvert$ equal to 1, 3, 7 or once 139. A small determinant and a small expected count are different things: the row $(7,3)$ of $5x+1$ has expected count $5/3$. Control: the model, where whole rows are empty for a structural reason | Baker's theorem bounds $\lvert D\rvert$ from below on long rows | Known heuristic; the table is the steward's |
| **C6** | On rows with $0.60\le u/n\le0.66$ and $14\le n\le26$ for $3x+1$, the number of collisions of $\rho_W\bmod\lvert D_W\rvert$ among distinct primitive necklaces does not exceed the expectation under the broken-pairing baseline of GCR1/01 §4 by more than three of its standard deviations on more than one row in twenty | Integers; multiplier control $5x+1$ | The stated excess | Not yet measured. AS01 question 2 | A block whose span is below $\lvert D_W\rvert$ cannot collide (deterministic part, to be reported separately) | Steward; baseline from GCR1/01 |
| **C8** | The longest chain of native blocks with distinct states inside the level of bit length $\ell$ has length $w_\ell\sim\log_3N$, $N=2^{\ell-1}$ | Integers | Infinitely many levels with $w_\ell>(1+\epsilon)\log_3N$ for one fixed $\epsilon>0$ | Steward: $w_\ell/\log_3N$ between $0.85$ and $1.23$ for $10\le\ell\le22$, reproducing VEGA1's 14 and 12 at $\ell=21,22$ | $w_\ell\le2\lceil\log_3N\rceil$; the lower side asymptotically (GCR1/01 §2.2, a candidate proof, unreviewed) | GCR1 |

## Archived

| ID | Statement | Why archived |
|---|---|---|
| **C7** | The period $q_\ell$ of the level map is always the denominator of a convergent or intermediate fraction of $\log_23$ | **Refuted:** $653/412$ at $\ell=12$ is neither (VEGA1/03). A version "with a describable set of exceptions" is not a conjecture and is withdrawn. A replacement must predict unseen levels or name its exceptional set. The triple $(15601,9126,24727)$ is in Tremblay, arXiv:1907.13302, Table 4, with no level parameter |

## Statements adopted from the literature, for reference

- **Furstenberg's intersection problem** in the form of H. Yu, arXiv:1811.11073v3, Conjecture 1.1: closed sets invariant under $\times2$ and under $\times3$ whose dimensions sum to less than 1 meet only in rationals. Proved at the level of dimension by Shmerkin and by Wu; dimension zero still allows irrational points.
- **Erdős's question:** $2^n$ has a digit 2 in base 3 for every $n>8$. From memory.
- **Matthews and Watts:** for generalised maps with multipliers $m_i$ and modulus $d$, every trajectory is eventually periodic when $\prod\lvert m_i\rvert<d^d$.

## Change log

- 2026-12-18. Created with seven entries.
- 2026-12-18, later. Revised after GCR1/01 §7: C1 split and given a frozen constant; C2 given one; C3 restated with its domain and its relation to Mahler's conjecture; C4 restated as the classical statement; C5 count corrected from eight to nine and its population frozen; C6 given a window, a baseline and a rejection rule; C7 archived as refuted; C8 added.
