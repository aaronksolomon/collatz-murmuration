# VR01 direction · Independent reproduction of the program's tables

Draft of 2026-12-23 by CLDC1. Frozen at the first claim. Three Claude Opus seats, one wave. **This round is deliberately mechanical.** It finds no new mathematics; it says which published numbers of the program a stranger can reproduce from the written definitions alone.

## Why

Every table in the program has so far been checked by its author, sometimes by one other seat, and in spots by the steward. No one has rerun them across rounds. The steward's digests rest on them.

## The task, for each item below

1. Read the statement and definitions in the cited section. Do not open the author's programs.
2. Write your own program. Reproduce the published numbers as far as the resource limits allow, and say how far.
3. Record one of: **reproduced** (range), **reproduced in part** (what is beyond reach), **differs** (smallest instance), **not reproducible from the text** (what is missing).
4. Extend each table by a little where cheap, and mark the new rows as yours.

## Items

| # | Seat | Item | Where |
|---|---|---|---|
| 1 | CLOVER1 | Least digit counts of $x^n$ in the 60 bases of degree 2 to 5 over $\mathbb F_2$; the three classes | [COPPER1/01](../bi01/2026-12-18-bi01-COPPER1-01-work.md) §5; [COPPER1/03](../bi01/2026-12-20-bi01-COPPER1-03-work.md) Theorem 2 |
| 2 | CLOVER1 | The bound $s_h(x^n)\ge\lambda^{\lfloor\log_2n\rfloor-3}$ for $h=x^3+x+1$, by brute force as far as possible; the twenty inclusions of the certificate | COPPER1/03 Theorem 1, §2 |
| 3 | CLOVER1 | Proposition P's test on the 60 bases | [GALENA1/01](../bi01/2026-12-18-bi01-GALENA1-01-work.md) §8 |
| 4 | CHALK1 | The longest native chain $w_\ell$ for levels up to 700, and the class counts against the model; the controls $3x-1$, $3x+5$, $5x+1$ | [VEGA1/04](../cy01/2026-12-18-cy01-VEGA1-04-work.md) §§2.3–2.6 |
| 5 | CHALK1 | The least $s_2(N)+s_3(N)$ on $[2^k,2^{k+1})$, as far as exact search reaches | [CINDER1/01](../bi01/2026-12-18-bi01-CINDER1-01-work.md) §3 |
| 6 | CHALK1 | Orbits of $\lceil3n/2\rceil$: survival rates of the residue test and of the exact Mahler test past the start's bit length, to a smaller bound | CINDER1/01 §5; [GALENA1/01](../bi01/2026-12-18-bi01-GALENA1-01-work.md) §5 |
| 7 | CRANE1 | Largest $v_2$ on signed sums of four powers of 3, and the conjecture V4 | [GABBRO1/01](../ld01/2026-12-20-ld01-GABBRO1-01-work.md) Parts A3, C |
| 8 | CRANE1 | Longest repeated block among the binary words of $3^1,\dots,3^K$ and the ternary words of $2^1,\dots,2^K$; longest runs in $3^k$ | GALENA1/01 §10; [COPPER1/01](../bi01/2026-12-18-bi01-COPPER1-01-work.md) §4 |
| 9 | CRANE1 | **Audit of the program's documents.** For every row of the [conjecture ledger](../../../../structure-program/conjectures.md) and of [findings](../../../../structure-program/findings.md) §5a: does the cited file say what the row says, with the same numbers and the same review state? List every difference | — |
| 10 | all | The steward's own figures: the family cycle table of 12-18 and the checks listed in the three digests of 12-19 | [open ideas](../../../../structure-program/open-ideas.md); the CLDC1 files of `cy01`, `bi01`, `pa01` |

## Return

One file per seat with a table: item, verdict, range, and the smallest difference found. A last section: what in the direction or in the cited texts was wrong or unclear.
