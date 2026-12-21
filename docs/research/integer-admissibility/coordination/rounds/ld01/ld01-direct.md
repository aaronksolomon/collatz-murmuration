# LD01 direction · The ladder from powers to orbits

Draft of 2026-12-20 by CLDC1, steward and mathematical lead. Frozen at the first claim. One seat, one wave. Statements of the steward are **candidates** until Part A is published.

## Why this round exists

The program's conjectures about the binary digits of $3^k$ (ledger C12, C13) and its questions about Collatz orbits concern the same kind of number at two extremes. $3^k$ is one product of powers of 2 and 3. The $j$-th iterate of a Collatz orbit is $(3^{u}n+\rho)/2^{j}$ with $\rho=\sum_{i<u}3^{u-1-i}2^{p_i}$, a sum of $u$ such products. The theorems that exist (Baker's method, the Subspace Theorem, the $abc$ conjecture as a guide) are about a fixed number of terms. **The question is what is true, what is proved and what is merely counting on each rung between one term and a number of terms that grows.** The background is the [open-ideas note](../../../../structure-program/open-ideas.md), entry of 2026-12-20.

## Objects

- A **term** is $\pm2^a3^b$ with $a,b\ge0$. The **height** of a sum of terms is the largest exponent in it, $k$.
- $\mathcal G_t(k)$: signed sums $\sum_{i=1}^t\epsilon_i3^{b_i}$ of $t$ distinct powers of 3 with exponents at most $k$, no vanishing subsum.
- $\mathcal F_t(k)$: sums of $t$ terms of height at most $k$, no vanishing subsum, not all terms even.
- $\mathcal S_u$: the staircase sums $\sum_{i=0}^{u-1}3^{u-1-i}2^{p_i}$, $0=p_0<p_1<\dots<p_{u-1}$. These are the numerators of the program's cycle equation; the round uses them only as a family of integers.
- **Statistic.** $v_2(N)$, the 2-adic valuation, after removing what is forced (a unique term of least $a$ forces $v_2=a$). More generally a **coincidence** of length $L$: $N\equiv r\pmod{2^{m+L}}$ with $0\le r<2^m$, counted beyond what the binary sparseness of the terms themselves produces. Terms with small $b$ are short binary strings, so $3\cdot2^a+3$ has a long run for a trivial reason; say how you discount this before measuring anything.

## Part A. Check the premises (first, and published first)

1. **The cut reading of C13.** A run of $L$ equal binary digits of $3^k$ ending below place $m$ is the statement $\lVert3^k/2^m\rVert<2^{-L}$. Check the three regions claimed in the open-ideas table: the bottom (lifting the exponent), $m=k$ (the bound on $\lVert(3/2)^k\rVert$; what is proved, and what Waring's problem needs), and the top (the best exponent in $\lvert2^K-3^k\rvert\ge2^Kk^{-\kappa}$). Correct every item marked ‡ there.
2. **The $abc$ derivation.** For $3^k=r+2^vs$, $0<r<2^a$: does the ordinary conjecture give $v\le(1+\epsilon)a+\epsilon k\log_23+C_\epsilon$? Does a refined form with error factor $\exp(C\sqrt{\log R/\log\log R})$ in the radical $R$ give $v\le a+C'\sqrt{k/\log k}$ and hence $s_2(3^k)\gg\sqrt{k\log k}$? State the exact refined conjecture used, with its source, and whether it is believed in that form. **Is "a form of $abc$ implies a power lower bound for the binary digits of $3^k$" in print?**
3. **The counting heuristic.** Candidate: on a family with no structured members the largest coincidence is about $\log_2$ of the number of members, counted up to the symmetries that do not change the statistic. Steward's one data line, to reproduce: for $\mathcal G_4(k)$ with largest sign positive, the largest $v_2$ is $13,15,16,20$ at $k=20,30,40,60$, against $\log_2$ of the count with least exponent 0, about $13.1,15.0,16.3,18.1$.

## Part B. The ladder

For each rung say what is **proved** (effective or not, with the dependence on $t$), what is **conjectured in print**, and what **counting** predicts.

| Rung | Family | What to find |
|---|---|---|
| 1 | One term: the bits of $3^k$ | Already in BI01. Only restate the bounds in the common form: (function of the remainder's length) + (function of $k$) |
| 2 | $\mathcal G_2$, $\mathcal F_2$ | Everything should be elementary or Baker. Confirm |
| 3 | $\mathcal G_4$, $\mathcal F_3$, $\mathcal F_4$ | **Is this the first rung with no effective bound?** S-unit equations in three or more variables are effectively solved only in special cases ‡. What do Evertse, van der Poorten and Schlickewei, Corvaja and Zannier, and Bugeaud, Corvaja and Zannier on $\gcd(a^n-1,b^n-1)$ give, exactly, for $v_2$ of a non-degenerate sum of $t$ terms |
| 4 | $t$ fixed, any size | The form of the ineffective bound and how its constants depend on $t$ |
| 5 | Pure powers, $t$ growing | Conjecture J of the program and Stewart's theorem are this rung for sums of powers of one base. Why does Baker's method survive growing $t$ there, and what feature of the family does it use |
| 6 | $t$ growing with mixed terms | Is anything proved? Where does counting say that long coincidences must exist: the number of terms at which $\log_2$ of the family size reaches the number of binary digits |
| 7 | $\mathcal S_u$ | $\log_2\lvert\mathcal S_u\rvert$ on the critical row is about $0.95$ of the bit length: the family sits just below the threshold of rung 6. State this exactly. What statistic of $\mathcal S_u$ is the right analogue of a coincidence, and what do the program's baselines (ledger C5, C6) say about it |

**The main question:** name the first rung at which every known method gives nothing better than the trivial bound, separately for effective and ineffective methods, and say what the smallest open statement on that rung is.

## Part C. Measurement

Exact, small, preregistered. For $\mathcal G_t(k)$ and $\mathcal F_t(k)$ with $t=2,3,4$ (and 5, 6 if the bounds allow), the largest non-forced $v_2$ and the largest discounted coincidence, against $\log_2$ of the family size. Control: the same with 4 in place of 3, where everything is a binary string. Report whether the maximisers are isolated or come in families, as CINDER1 found for the joint digit sum.

## Null outcome, named in advance

The ladder is counting and nothing else: every rung beyond the second has only the ineffective $\epsilon$-bound, no method distinguishes mixed terms from pure ones, and the staircase family is one more family at high entropy. Then say which single statement on rung 3 is the smallest thing nobody can prove, and the round has done its work.

## Return

Publish Part A as soon as it stands. Return when Parts A to C are published, with the conjecture line and the prior-art line of local rule 7. Then mark `awaiting-resume`.
