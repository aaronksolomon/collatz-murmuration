# Order-Apéry Binary-Seam And Higher-Skip Push — Proof Audit

Date: 2026-08-04

Status: completed claim-by-claim audit; verified statements promoted as
`OAC-R13`--`OAC-R16`; higher-skip existence remains open

Source snapshot:
[`snapshots/order-apery-higher-skip-theory-return-2026-08-04.txt`](./snapshots/order-apery-higher-skip-theory-return-2026-08-04.txt)

Source SHA-256:
`c746e5fd5b1c394d882747cbca6977cb850ae84aad1586c8823e7c80e6fbb3b7`

## 1. Disposition

| Received claim | Verdict | Repository action |
|---|---|---|
| Cycle-facing strip $1/2<z/u<2/3$ | Proved after least-period scope was made explicit | Promoted in `OAC-R13.1` |
| Three-cell binary seam and $8\nmid(S_+(F)-D)$ | Proved on both gcd branches | Promoted as `OAC-R13` |
| Exact carry skips satisfy $m\not\equiv1\pmod8$; unit carry is impossible | Proved | Promoted as `OAC-R13.4` |
| Four-state seam transition table | Proved | Promoted in `OAC-R14` |
| Adjacent decoded rungs are seam-inverted and incomparable; no three consecutive rungs decode | Proved without assuming endpoint comparability | Promoted as `OAC-R14.1` |
| Binary filtration and descent-chain compression | Proved with the complete-descent and polynomial-window hypotheses stated explicitly | Promoted as `OAC-R14.2`--`OAC-R14.5` |
| Cover-star bracketing and discrete corner budget | Proved | Promoted as `OAC-R15` |
| Apéry defect-walk decomposition | Proved only for an already-existing exact higher carry | Promoted as `OAC-R16` with existence firewall |
| Every first defect extends to an exact higher carry or forces decoder contradiction | Open | Recorded as `OAC-03/D2`, not promoted |
| Noncoprime longitudinal return must close the transverse defect | Correct program interface, not yet a theorem | Recorded as `OAC-03/D5` |
| Defect-transition graph and low-binary automaton | Well-posed computation requests | Recorded in Direction 03; not run in this theory-ingest round |

## 2. Verification Details

### 2.1 Cycle strip and three-cell count

For a least-period nontrivial positive cycle, `NDC-R7.4` gives
$x_{\min}\equiv3\pmod4$.  The only smaller positive odd states lie in the
trivial basin, so $x_{\min}\ge7$.  The exact product `NDC-R7.6` yields

```math
\frac{2^{n/u}}3
\le1+\frac1{3x_{\min}}
\le\frac{22}{21},
```

hence $z/u<2/3$.  Since $D>0$ gives
$z/u>\log_2 3-1>1/2$, the received strip is correct.  A repeated
presentation of a least-period word has the same ratio, so the conclusion is
row-level.  The integral strip already forces $u\ge5$.

With $A_2=u+a-b-3$, solving for $b$ changes the weak full-row triangle
inequality to

```math
an\le(A_2+3)z.
```

Because $1/3<z/n<2/5$, the counts at $A_2=0,1,2$ are respectively
$\lfloor3z/n\rfloor=\lfloor4z/n\rfloor=\lfloor5z/n\rfloor=1$.
The cells and weights in `OAC-R13` follow directly.  They are strict-interior
cells even on noncoprime rows; no sheet-seam identification is being used.

### 2.2 Convex residue obstruction

The difference of nested ideals is order-convex.  Its footprint on the chain
$c_0\prec c_1\prec c_2$ may therefore be any binary word except $101$.
After multiplication by the odd unit $3^{5-u}$ modulo $8$, the eight formal
footprints give

| footprint | $000$ | $001$ | $010$ | $011$ | $100$ | $110$ | $111$ | $101$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| scaled residue | $3$ | $7$ | $1$ | $5$ | $4$ | $2$ | $6$ | $0$ |

Thus zero residue occurs only for the nonconvex word.  Since $D$ is odd,
$S_+(F)=mD$ converts this to $8\nmid(m-1)$ exactly.  This argument is scalar
but gcd-independent because OAC-R1 gives the same longitudinal cell weights
and ideal order on both branches.

### 2.3 Seam states and adjacent rungs

The four ideal residues are the initial-segment sums of the three seam-cell
weights.  For even $u$ they are $(0,3,5,1)$; for odd $u$ they are
$(0,1,7,3)$.  Subtraction against $D\equiv-3^u\pmod8$ gives the received
transition table exactly.  Even without nesting, the unique ordered pair of
states whose masses differ by $D$ is $3\to0$.  Hence adjacent decoded rungs
are incomparable and three consecutive decoded rungs are impossible.

### 2.4 Filtration scope repair

For $K\le u-3$, fixed-$A_2$ counting gives

```math
|\mathcal B_K^{(2)}|
=
\sum_{A=0}^{K-1}\left\lfloor\frac{(A+3)z}{n}\right\rfloor
=
\frac{z}{2n}K^2+O(K).
```

An exact carry unchanged on this region has all weights divisible by $2^K$,
so its skip is divisible by $2^K$.  Along a nested chain, every low-binary
cell disappears at most once.  The stronger $O((\log n)^2)$ conclusion
requires a **complete** descent with skip sum $j$ and the existing polynomial
rung window, which makes
$K=\lceil\log_2(j+1)\rceil=O(\log n)$ and $K\le u-3$ at cycle scale.  These
hypotheses are explicit in the promoted theorem.

### 2.5 Cover-star and discrete budget

For a first crossing $S_+(F)=D+e$, inclusion minimality gives
$w_i>e$ at every minimal generator.  Adding one generator back to the child
is legal and brackets the lower-rung target by $-e$ and
$d_i=w_i-e>0$.  Distinct Frobenius cells have distinct $2$--$3$-unit weights,
so the $d_i$ are distinct positive integers.  The inequalities

```math
\sum_i d_i\le D-(r-1)e,
\qquad
\sum_i d_i\ge\frac{r(r+1)}2
```

prove the discrete budget.  Averaging proves the stated
$D/(2r-1)$ one-sided proximity.  The finite $e=1$ witness confirms that this
bracket alone does not make the central target decode.

### 2.6 Defect-walk existence firewall

Inside an exact filter of total mass $mD$, the remaining mass at state
$(q,e)$ is $(m-q)D-e$ and therefore contains a shifted-threshold crossing of
mass at least $D-e$.  Inclusion-minimal choice supplies the next state.  For
$r\ge2$, the OAC-R5 proof at threshold $D-e$ places the new total strictly
between $D$ and $2D$, so the level rises by exactly one and the received
defect and discrete-corner inequalities follow.  A principal move may cross
several levels.

This is a decomposition theorem inside a supplied exact higher carry.  It
does not show that an arbitrary $D+e_1$ first crossing extends to such a
carry, nor that a decoded parent with a locked defect is inconsistent.  That
is the new central closure debt.

## 3. Finite Cross-Check

The saved exact first-crossing panel contains `37` cores on the coprime rows
$3\le u\le10$.  Direct replay of the seam footprint and residue formulas on
the raw CSV found:

- `0` defects divisible by $8$;
- footprint counts
  $\{001:1,010:1,011:6,100:1,110:4,111:24\}$;
- no nonconvex $101$ footprint; and
- the unique $e=1$ core has footprint $010$ and scaled residue $1$.

This is an exact finite consistency check of `OAC-R13`, not part of its
proof and not evidence for defect return.

## 4. Strategy Disposition

The push changes the target inside the existing Direction 03 epoch rather
than opening a new local direction version.  The forbidden unit endpoint
removes “decrease $D+e$ to $D$” from the active program.  Direction 03 now
organizes exposed closure as

```math
\text{strict first defect}
\longrightarrow
\text{principal leap or nonprincipal defect walk}
\longrightarrow
\text{higher-skip return or decoder exclusion}.
```

The proof boundary remains exact: no higher-skip promotion theorem, locked
defect exclusion, or noncoprime transverse-return theorem is claimed.
