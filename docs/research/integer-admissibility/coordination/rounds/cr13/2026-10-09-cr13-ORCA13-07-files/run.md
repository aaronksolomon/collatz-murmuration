# ORCA13 / CR13 / 07 — bounded entropy/absorption verification

- **Owner:** ORCA13 (continuing immutable token ORCA13-20261009-7Z4K1P8D6R3M9Q2N), actively resumed on 2026-10-09 America/Los_Angeles.
- **Status:** preregistered *before* any numerical experiment. Supporting local checks only; no long/external/paid jobs or installations.
- **Question:** adversarially falsify (a) the cyclic binary factor cap ENT1.2 from the exact quotient height, (b) the six-choice coprime upper-nearcritical row generator ENT3, and (c) exact $a=3$, $C=Q=7$, $R=1$ on those rows. A no-falsifier run is a bounded check, not independent semantic review.
- **Predicate/domain 1:** all $6\le u\le18$, $1\le k\le\lfloor u/5\rfloor$, all binary gap vectors $b\in\{0,1\}^u$ with weight $k$ (max $\binom{18}{3}$), retain those whose $H_t=\lfloor tk/u\rfloor-\sum_{i<t}b_i$ is nonnegative. For each retained word and $1\le s<u$, compute cyclic factor count and verify ENT1.2 for actual $B=\max H_t$; also verify the strongest cyclic window weight bound ENT1.1 exactly. Stop on first violation, preserve full $(u,k,b,H,s)$.
- **Predicate/domain 2:** use Decimal 90-digit $\log 2,\log 3$ to produce the first 16 continued-fraction convergents of $\alpha=2(\log_2 3-1)$, pair adjacent upper/lower convergents and choose the earliest of six admissible $A$ values. For each pair with $u=6m\le1800$, verify by exact integers $\gcd(u,k)=1$, $0<3k<u$, $2^n>3^u$, $7\mid D$, $R=1$, and Decimal $18\le u(n-u\log_2 3)<1008$. Verify legal mechanical $b=c$ and one binary adjacent-swap profile with primitive exact gap gcd $a=3$. Check actual finite ENT1.5 bound at $B=0,1,2$ for informative *firing/nonfiring* only; do not treat nonfiring as counterexample.
- **Command and implementation:** Python 3 standard library only (decimal, itertools, math), stored as \`check.py\` in this matching files folder, no randomness, no network. Single execution \`python3 check.py\`; ≤60 seconds, ≤20,000 binary words, ≤18 factor window lengths, ≤16 continued-fraction candidates, max $u\le1800$ (exact large integers manageable).
- **Checkpoints:** print counters after each finished $u$, preserve any failure immediately, terminal counts/first material exact examples in this run.md; code preserved with its exact command. Stop on any invariant failure with nonzero exit.
- **Favored:** no inequality violations and demonstrably nonempty absorbed nearcritical rows; next analytic proof audit of ENT1–ENT3 and a genuinely higher-height factor-rich same-root carrier. **Adverse:** smallest explicit false bound, fix/withdraw dependent theorem before using it. **Null:** no eligible row under cap, preserve reason and use analytic infinite generator without finite extrapolation.
- **Source revision:** frozen CR13 blob b5e7c139679f19ae4ed018d53c47738965f58fe2; [ORCA13/07](../2026-10-09-cr13-ORCA13-07-work.md), candidate ENT1–ENT3. No independent theorem approval inferred.


## Completed finite return (2026-10-09)

- Python 3.13.5, standard-library deterministic checks; runnable checker [check.py](check.py). An initial scratch output contained repeated convergent pairs; a deduplicated rerun gives **two distinct** absorbed rows. No installations, long jobs or paid/external models.
- Exact exhaustive small combinatorial domain: 26 $(u,k)$ pairs with $6\le u\le18$, $k\le\lfloor u/5\rfloor$; **235** canonically legal binary words and **3,488** indexed factor-window checks; **zero violations** of ENT1.1–ENT1.2.
- Generated nontrivially absorbed critical rows all passed exact $D>0$, $D\bmod7=0$, coprimality $\gcd(u,k)=1$, and valid canonical primitive binary height-one swap checks.

| Row $(u,n,k)$ | $u\varepsilon$ (approx) | $B=0$: $(s,\text{cap})$ | $B=1$ | $B=2$ |
|---|---:|---|---|---|
| $(96,153,19)$ | 80.985593 | $(6,22)$ fires | $(8,93)$ fires | $(10,386)$ does not fire |
| $(1164,1845,227)$ | 120.647623 | $(10,56)$ fires | $(12,794)$ fires | $(14,3473)$ does not fire |

The exact determinant at $(u,n)=(96,153)$ is
$D=5055296100511736689991458993057426860171756671$, a positive
multiple of $7$. **Fires** means the finite binary-language cap is
strictly less than $u$; at $(96,153,19)$, at most 93 distinct length-8
binary quotient factors cannot distinguish 96 integer cyclic states.
Thus there is **no** primitive positive integer endpoint in the stated
binary height-$\le1$ subdomain. It is *not* a whole-row or arbitrary-alphabet
exclusion. Non-firing $B=2$ supplies no endpoint existence.

Exact arithmetic was used for the determinants, numerators, modular residues,
factor counts and bounds; 90-digit Decimal logs selected/checked
continued-fraction parameters. This finite return corroborates the
combinatorial theorem but is neither its proof nor an independent audit.
A stronger arbitrary-nonnegative-alphabet analytic companion now appears
in [ORCA13/08](../2026-10-09-cr13-ORCA13-08-work.md).
