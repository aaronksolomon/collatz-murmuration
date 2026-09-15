# Resonant Transfer Empirical Results

Date: 2026-07-22  
Status: reviewed finite evidence; no uniform legal-rigidity theorem claimed

This file follows the empirical-results requirements of
[`results-file-standard.md`](../../../../results-file-standard.md).  It contains
only durable findings that materially constrain future Resonant Transfer
theory.  Exact finite certificates promoted as mathematical results remain in
[`resonant-transfer-results.md`](resonant-transfer-results.md); in
particular, the first exact height-two legal-loss wall crossing is RT-R11 and
is not duplicated here.

## RT-E1 — Finite interval-hull exclusion hierarchy

**Status: Empirical — exhaustive on the stated finite population.**

**Question and definitions.**  For each repayment circuit in the finite
population below, form every proper cyclic RT-R10 interval residual, combine
the resulting endpoint lower bounds through radius $R$, and let $R_{\min}$ be
the first radius at which the exact weighted lower gap is positive.  A
base-positive circuit has $R_{\min}=0$.

**Domain.**  The input is the following exact deterministic population.  On a
coprime positive-$D$ row put

```math
a_s
:=
\left\lfloor\frac{(s+1)z}{u}\right\rfloor
-
\left\lfloor\frac{sz}{u}\right\rfloor,
\qquad
c_s:=\min\{H,K_s+a_s\},
\qquad
K_0=K_u=0.
```

For $0\le s<u-1$, set $K_{s+1}=0$ when $c_s=0$.  Otherwise the six generator
updates are

| policy | $H$ | update when $c_s>0$ |
|---|---:|---|
| `h1_sparse` | 1 | $\mathbf1_{\{r<0.18\}}$ |
| `h1_dense` | 1 | $\mathbf1_{\{r<0.68\}}$ |
| `h1_sticky` | 1 | $\mathbf1_{\{r<0.93\}}$ if $K_s=1$, else $\mathbf1_{\{r<0.52\}}$ |
| `h2_dense` | 2 | $J_{c_s}$ |
| `h2_sticky` | 2 | if $K_s=c_s=2$, then $2$ for $r<0.92$ and $J_1$ otherwise; else $c_s$ for $r<0.72$ and $J_{c_s}$ otherwise |
| `h2_reset` | 2 | if $c_s=2$, then $2,1,0$ for $r<0.58$, $0.58\le r<0.70$, $r\ge0.70$; if $c_s=1$, then $\mathbf1_{\{r<0.48\}}$ |

Here $r$ is the next `random()` value and $J_c$ the next
`randrange(c+1)` value from Python 3.12 `random.Random`; calls occur only in
the displayed branches.  For a row $n$ and policy index $i=0,\ldots,5$ in
the displayed order, one generator stream is initialized with

```math
\text{seed}_{p}+100003n+997i.
```

Panel $p=0$ has $\text{seed}_0=20260719$, $100$ sequential requests per
policy, and one row $(n,u(n))$ for every $40\le n\le300$, where

```math
u(n)
:=
\max\left\{
u:
2^n>3^u,
\quad
\gcd(n,u)=1,
\quad
n-u\le u<2(n-u)
\right\}.
```

Panel $p=1$ has $\text{seed}_1=20260720$, $1{,}000$ requests per policy on

```math
\begin{aligned}
\mathcal R_1=\{&
(303,191),(304,191),(317,200),(347,218),\\
&(351,220),(388,243),(389,245),(392,247),\\
&(423,266),(424,267),(426,265),(446,281),\\
&(453,284),(454,285),(489,308),(499,314),\\
&(503,317),(509,321),(537,338),(544,343),\\
&(560,353),(573,361),(588,367),(596,375)\}.
\end{aligned}
```

A request is retained only when its height is exactly $H$ and it is new on
its row.  This gives $155{,}220$ and $144{,}000$ bridges in the two panels.
Let $Q_K^{\mathrm K}$ be the Knight-ordered boundary polynomial and
$m_{\max}(K)$ the largest cyclic gap between its nonzero coefficients.
Retain exactly those bridges satisfying

```math
3^{m_{\max}(K)}D
<
2^{n+1}\lVert Q_K^{\mathrm K}\rVert_1,
```

and, for the unique degree-$<u$ rational polynomial $B_K^{\mathbb Q}$ with

```math
(2X^z-3)B_K^{\mathbb Q}
\equiv
Q_K^{\mathrm K}
\pmod{X^u-2},
```

also

```math
[X^r]B_K^{\mathbb Q}>0
\qquad(0\le r<u).
```

The result is exactly $5{,}874$ repayment circuits with $407{,}037$
contracted edges: $1{,}345$ circuits have height one and $4{,}529$ height
two.  It contains $5{,}852$ base-positive records and all $22$
negative-base-gap records.  The panelwise
$\operatorname{BaseSurv}$ counts are $(12{,}890,5{,}700)$ and the final
counts are $(3{,}739,2{,}135)$.  This is not an exhaustive language of all
legal bridges.

**Method.**  `tools/probe_cbr_r7_low_height.py` and
`tools/probe_cbr_r7_factor_conditioned.py` implement the displayed generator;
`tools/probe_cbr_low_height_structure.py` constructs the repayment circuits.
`tools/probe_rt_interval_hull.py` then uses exact integer interval elimination
and exact algebraic sign certification at $\alpha=2^{1/u}$.  Every maximizing
interval witness and simultaneous endpoint bound is retained.  The final
detached reproduction command is:

```text
screen -dmS ia_rt_interval_hull_20260722 /bin/zsh working_data/resonant_transfer/run_rt_interval_hull_20260722.zsh
```

**Finding.**  All 22 negative-base-gap records are excluded.  The complete
radius distribution on the input population is

```math
\#\{R_{\min}=0\}=5{,}852,\quad
\#\{R_{\min}=1\}=17,\quad
\#\{R_{\min}=2\}=2,\quad
\#\{R_{\min}=4\}=2,\quad
\#\{R_{\min}=6\}=1.
```

Scanning the base panel by increasing $n$, displayed policy order, and request
number, and numbering the $\operatorname{BaseSurv}$ survivors, the hardest case is
record $2841$ on $(65,41)$:

```math
\begin{aligned}
K^{(2841)}=(&0,0,1,1,2,2,2,1,1,2,2,2,2,0,0,0,0,0,1,1,0,\\
&1,0,0,0,0,1,1,2,1,1,2,2,2,1,2,2,2,0,0,1,0).
\end{aligned}
```

It has $R_{\min}=6$ and the certified final gap lies in

```math
\left[
0.235630010046692281995716538240945369612267247437087658345033039,
\quad
0.235630010046692281995716538240945373859135070832810601529015923
\right].
```

**Research significance.**  Fixed-radius motif matching is too narrow even on
the current residual: the two most difficult records require different
depths.  The monotone interval hull is therefore the relevant finite object
for a window-descent or local-potential theorem.

**Artifacts.**

- [population summary](../../../../../../working_data/central_bridge/cbr_r7_low_height_multi_run_summary.md)
- [base bridge records](../../../../../../working_data/central_bridge/cbr_r7_low_height_n40_n300_20260719_records.csv)
- [structural-population summary](../../../../../../working_data/central_bridge/cbr_low_height_structure_20260720_summary.md)
- [summary](../../../../../../working_data/resonant_transfer/rt_interval_hull_20260722_summary.md)
- [classifications](../../../../../../working_data/resonant_transfer/rt_interval_hull_20260722_records.csv)
- [certificates](../../../../../../working_data/resonant_transfer/rt_interval_hull_20260722_certificates.jsonl)
- [metadata](../../../../../../working_data/resonant_transfer/rt_interval_hull_20260722_metadata.json)
- [log](../../../../../../working_data/resonant_transfer/rt_interval_hull_20260722.log)

**Boundary.**  This entry supplies no row-uniform radius, no pin-perfect
classification, and no exclusion outside the 5,874-record population.

## RT-E2 — Short-decoder stratification of the first legal sheet language

**Status: Empirical — exhaustive on the stated finite/template domains.**

**Question and definitions.**  Apply the RT-R9 no-wrap decoder to a legal
noncoprime source language.  Record the first failed condition among centered
code-sum divisibility, carry range, cyclic integration, and constant
intercept; independently compare acceptance with the direct RT-R6 cofactor
class.

**Domain.**  For a reduced row $(n_0,u_0)$ put $z_0=n_0-u_0$,

```math
a_s^{(0)}
:=
\left\lfloor\frac{(s+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{sz_0}{u_0}\right\rfloor,
```

and define the complete endpoint-zero height-at-most-two language

```math
\mathcal B_{n_0,u_0}
:=
\left\{
(K_0,\ldots,K_{u_0}):
K_0=K_{u_0}=0,
\quad
0\le K_s\le2,
\quad
K_{s+1}\le K_s+a_s^{(0)}\ (0\le s<u_0)
\right\}.
```

Its sizes on $(5,3),(8,5),(13,8)$ are $2,7,81$.  For a finite dictionary
$\mathcal B$, define the unique repeated-background/single-replacement set

```math
\mathcal T_d(\mathcal B)
:=
\{(K,\ldots,K):K\in\mathcal B\}
\cup
\left\{
(J_0,\ldots,J_{d-1}):
\exists\,K,K'\in\mathcal B,\ K\ne K',
\quad
\exists\,j\in\{0,\ldots,d-1\},
\quad
J_j=K',\ J_i=K\ (i\ne j)
\right\}.
```

The source inventory is exactly

```math
\begin{aligned}
\mathcal S={}&
\mathcal B_{5,3}^2
\sqcup
\mathcal B_{8,5}^2
\sqcup
\mathcal B_{13,8}^2
\sqcup
\mathcal B_{5,3}^3\\
&\sqcup
\mathcal T_5(\mathcal B_{8,5})
\sqcup
\mathcal T_{13}(\mathcal B_{8,5}).
\end{aligned}
```

The first three summands contain $6{,}614$ ordered pairs; the remaining
summands have sizes $8$, $217$, and $553$, totaling $7{,}392$.  The last two
are exhaustive only inside the displayed templates.

For a tuple of length $d$, the ambient row and decoder quantities are

```math
\begin{gathered}
(n,u)=d(n_0,u_0),
\qquad
\mathsf U:=2^{n_0},
\qquad
\mathsf V:=3^{u_0},\\
D_0:=D_{\mathrm{red}}:=\mathsf U-\mathsf V,
\qquad
S_d:=D_{\mathrm{cof}}
:=
\frac{\mathsf U^d-\mathsf V^d}{\mathsf U-\mathsf V},\\
H:=\max_{j,s}K_s^{(j)},
\qquad
\omega_s^{(0)}
:=
2^{s+\lfloor sz_0/u_0\rfloor}3^{u_0-1-s},\\
C_H^{\mathrm{sh}}
:=
\left\lfloor
\frac{(1-2^{-H})\sum_{s=0}^{u_0-1}\omega_s^{(0)}}{\mathsf U}
\right\rfloor.
\end{gathered}
```

**Method.**  `tools/probe_rt_legal_source_inventory.py` constructs each source
with exact integer sheet, cylinder, obstruction, augmentation, and block-loss
data.  `tools/probe_rt_short_carry_decoder.py` then applies RT-R9.13--RT-R9.15
in exact integer arithmetic.  The detached reproduction commands are recorded
in the linked summaries.

**Finding.**  Every source satisfies $4C_H^{\mathrm{sh}}<D_0$, and decoder
acceptance agrees with the direct cofactor class on all 7,392 records.  The
first-stage counts are

| Decoder outcome | Sources |
|---|---:|
| centered-difference sum failure | 3,944 |
| carry-range failure | 3,332 |
| nonconstant intercept | 10 |
| constant intercept | 106 |

All 106 acceptances are repeated constant-block tuples.  The 10 deepest
heterogeneous near-hits are exhaustive $d=2$ pairs over $(13,8)$ with
$C_H^{\mathrm{sh}}=1$.  Their intercept oscillations are 17,941 in six
orientations and 11,417 in four.  Source $193$ is the explicit case

```math
\begin{gathered}
K^{(0)}=(0,0,0,0,0,0,0,1,0),
\qquad
K^{(1)}=(0,0,1,1,1,2,0,0,0),\\
\boldsymbol\delta=(1024,4212),
\qquad
\mathbf c^{\mathrm{sh}}=(1,-1),
\qquad
\mathbf r=(0,1),
\qquad
\mathbf q=(-7168,10773).
\end{gathered}
```

It reaches bounded cyclic carry and fails only intercept constancy, with
exact oscillation $17{,}941$.

RT-R13 later closes all ten cases uniformly: every one has decoded carry
$c=\pm1$, whereas every legal constant seam requires $c\in4\mathbb Z$.

The companion bounded carry/lift-image classification also finds exactly 106
closed walks, all constant proper powers.  Its 7,392 reduced-class groups are
singleton fibers, so that particular lift-image screen cannot test
representative multiplicity.

**Research significance.**  The decoder is computationally faithful to the
RT-R6 cofactor obstruction, and the finite residual reaches the intercept
condition rather than failing only at congruence.  At the same time, the
singleton-fiber diagnosis identifies why that first language could not test
the central representative-lift question.

**Artifacts.**

- [source summary](../../../../../../working_data/resonant_transfer/rt_legal_source_inventory_20260722_summary.md)
- [source records](../../../../../../working_data/resonant_transfer/rt_legal_source_inventory_20260722_records.jsonl)
- [decoder summary](../../../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722_summary.md)
- [decoder records](../../../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722_records.csv)
- [decoder failures](../../../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722_failures.jsonl)
- [carry/lift summary](../../../../../../working_data/resonant_transfer/rt_legal_carry_graph_20260722_summary.md)
- [lift groups](../../../../../../working_data/resonant_transfer/rt_legal_carry_graph_20260722_lift_groups.jsonl)
- [inventory log](../../../../../../working_data/resonant_transfer/rt_legal_source_inventory_20260722.log)
- [decoder log](../../../../../../working_data/resonant_transfer/rt_short_carry_decoder_20260722.log)

**Boundary.**  Absence of a heterogeneous closure is established only on the
displayed exhaustive/template language.  Singleton lift fibers are a
limitation of that language, not evidence for general lift-image rigidity.

## RT-E3 — Upper-convergent motif-transport calibration

**Status: Empirical — sampled.**

**Question and definitions.**  Test whether one fully specified local
signature and decorated pin key from the $(65,41)$ source circuits occurs on
the next upper convergent $(485,306)$.  For consecutive contracted edges,
write

```math
A_i:=2^{\alpha_i},
\qquad
B_i:=3^{m_{i+1}},
```

where $m_i$ is the source span, $\nu_i$ its mechanical increment count,
$q_i$ its signed source, and $\tau_i$ its ordered boundary-height transition.
Here $\alpha_i:=m_i+\nu_i$. Let $p_i$ be the least positive simultaneous CRT
representative

```math
\begin{aligned}
p_i&\equiv-3^{-m_i}q_{i-1}\pmod{2^{\alpha_{i-1}}},\\
p_i&\equiv 2^{-\alpha_i}q_i\pmod{3^{m_{i+1}}},
\end{aligned}
```

and put

```math
e_i
:=
\frac{q_i-A_ip_i+B_ip_{i+1}}{A_iB_i}.
```

The exact local signature and decorated key are

```math
\begin{aligned}
\mathfrak s_i
&:=
(m_i,m_{i+1},m_{i+2},\nu_i,\nu_{i+1},
q_i,q_{i+1},\tau_i,\tau_{i+1}),\\
\mathfrak k_i
&:=
(A_i,B_i,e_i,e_{i+1},A_{i+1}e_i+B_ie_{i+1},
q_i,q_{i+1},m_i,m_{i+1},m_{i+2}).
\end{aligned}
```

The source pair tested here is

```math
\begin{aligned}
\mathfrak s_\star&=(1,1,1,1,0,-3,-3,0\mathbin{\to}2,0\mathbin{\to}2),\\
\mathfrak k_\star&=(4,3,0,-2,-6,-3,-3,1,1,1).
\end{aligned}
```

**Domain.**  On $(n,u,z)=(485,306,179)$ put

```math
a_s
:=
\left\lfloor\frac{(s+1)z}{u}\right\rfloor
-
\left\lfloor\frac{sz}{u}\right\rfloor,
\qquad
c_s:=\min\{2,K_s+a_s\},
\qquad
K_0=K_u=0.
```

For attempt $i=1,\ldots,10{,}000$, choose `h2_dense`, `h2_sticky`,
`h2_reset` cyclically in that order, initialize Python 3.12
`random.Random(20260722+1000003i)`, and generate $K_{s+1}$ for
$0\le s<u-1$.  Set it to zero when $c_s=0$; otherwise the three updates are

```math
\begin{array}{c|l}
\text{policy}&K_{s+1}\\ \hline
\mathsf{h2\text{-}dense}&J_{c_s}\\
\mathsf{h2\text{-}sticky}&
K_s=c_s=2:\ 2\ (r<0.92),\ J_1\ (r\ge0.92);
\quad\text{else }c_s\ (r<0.72),\ J_{c_s}\ (r\ge0.72)\\
\mathsf{h2\text{-}reset}&
c_s=2:\ 2\ (r<0.58),\ 1\ (0.58\le r<0.70),\ 0\ (r\ge0.70);
\quad c_s=1:\ \mathbf1_{\{r<0.48\}}
\end{array}
```

where $r$ is the next `random()` value and $J_c$ the next
`randrange(c+1)` value, invoked only in the displayed branch.  All $10{,}000$
outputs are distinct and have exact height two; coprimality makes their gap
words primitive.

For each output let $Q_K^{\mathrm K}$ be its Knight boundary polynomial and
$m_{\max}$ the largest cyclic gap between nonzero Knight-ordered
coefficients.  The two exact filters are

```math
\operatorname{BaseSurv}(K)
\Longleftrightarrow
3^{m_{\max}}D<2^{n+1}\lVert Q_K^{\mathrm K}\rVert_1,
```

and

```math
(2X^z-3)B_K^{\mathbb Q}
\equiv Q_K^{\mathrm K}\pmod{X^u-2},
\qquad
\operatorname{PosResp}(K)
\Longleftrightarrow
[X^r]B_K^{\mathbb Q}>0\ (0\le r<u),
```

where $B_K^{\mathbb Q}$ is the unique rational polynomial of degree $<u$.

**Method.**  `tools/probe_rt_c6_motif_transport.py` constructs each exact
contracted circuit, applies the two displayed filters, computes every
$(\mathfrak s_i,\mathfrak k_i)$ in integer arithmetic, and tests
pin-perfectness.
Reproduction:

```text
screen -dmS ia_rt_c6_transport_20260722 /bin/zsh working_data/resonant_transfer/run_rt_c6_motif_transport_20260722.zsh
```

**Finding.**  Exactly $3{,}913$ sampled bridges fail the base-survival
inequality.  All remaining $6{,}087$ have coefficientwise positive repayment
response.  Across every circuit position of those survivors,

```math
\#\{(K,i):(\mathfrak s_i,\mathfrak k_i)
=(\mathfrak s_\star,\mathfrak k_\star)\}
=976.
```

No survivor is pin-perfect.  A concrete occurrence is attempt $12$ at
zero-based circuit center $39$:

```math
p_{39}=6,
\qquad
p_{40}=9,
\qquad
(e_{39},e_{40})=(0,-2),
\qquad
(\mathfrak s_{39},\mathfrak k_{39})
=(\mathfrak s_\star,\mathfrak k_\star).
```

**Research significance.**  The computation shows that this explicit fully
decorated source key genuinely transports to the next upper convergent.

**Artifacts.**

- [summary](../../../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_summary.md)
- [attempts](../../../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_attempts.csv)
- [matched bridges](../../../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_bridges.jsonl)
- [embedding certificates](../../../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_embeddings.jsonl)
- [metadata](../../../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722_metadata.json)
- [log](../../../../../../working_data/resonant_transfer/rt_c6_motif_transport_20260722.log)

**Boundary.**  This deterministic seeded sample is not a probability model or
an exhaustive bridge language.  The $976$ occurrences establish neither a
uniform transport law nor a congruence-window radius.

For RT-E4--RT-E6, on a reduced row $(n_0,u_0)$ put

```math
z_0:=n_0-u_0,
\qquad
D_0:=2^{n_0}-3^{u_0},
\qquad
\omega_s^{(0)}
:=
2^{s+\lfloor sz_0/u_0\rfloor}3^{u_0-1-s},
```

and, for an endpoint-zero legal height profile
$K=(K_s)_{s=0}^{u_0}$, define its exact reduced loss

```math
\Delta_0(K)
:=
\sum_{s=0}^{u_0-1}
\omega_s^{(0)}\left(1-2^{-K_s}\right).
```

## RT-E4 — Injective common-suffix collision pilots

**Status: Empirical — exhaustive on the stated finite prefix languages.**

**Question and definitions.**  On $(n_0,u_0,z_0)=(65,41,24)$, let a
length-$r$ height-$M$ prefix satisfy

```math
K_0=0,
\qquad
0\le K_s\le M,
\qquad
K_{s+1}\le K_s+a_s^{(0)}
\quad(0\le s<r-1),
```

where

```math
a_s^{(0)}
:=
\left\lfloor\frac{(s+1)z_0}{u_0}\right\rfloor
-
\left\lfloor\frac{sz_0}{u_0}\right\rfloor.
```

Its scaled partial loss and exact collision key are

```math
\Delta_{M,r}^{\mathrm{pre}}(K)
:=
\sum_{s=0}^{r-1}
\omega_s^{(0)}
\left(2^M-2^{M-K_s}\right),
\qquad
\mathcal K_{M,r}(K)
:=
\left(
K_{r-1},
[\Delta_{M,r}^{\mathrm{pre}}(K)]_{2^M D_0}
\right).
```

Search for distinct prefixes with equal $\mathcal K_{M,r}$. Appending the
common all-zero suffix gives complete legal profiles $K,K'$ with

```math
2^M\Delta_0(K)
\equiv
2^M\Delta_0(K')
\pmod{2^M D_0},
```

hence $\Delta_0(K)\equiv\Delta_0(K')\pmod{D_0}$.

**Domain.**  Both searches use reduced row $(65,41)$:

| Height cap | Prefix length | Complete legal prefixes |
|---:|---:|---:|
| 1 | 26 | 944,784 |
| 2 | 21 | 1,534,626 |

**Method.**  `tools/probe_rt_reduced_class_collisions.py` streams every legal
prefix and hashes $\mathcal K_{M,r}$ with exact integer arithmetic.  It
reconstructs and verifies every collision immediately. Reproduction commands
are recorded in the linked summaries.

**Finding.**  Every state is distinct in both languages.  Thus there are zero
certified pairs under this sufficient common-suffix construction.

**Decisive zero-case.**  The complete $(M,r)=(2,21)$ language contains
$1{,}534{,}626$ distinct keys and no collision.

**Research significance.**  The negative result rules out straightforward
volume enlargement of the common-suffix strategy.  A useful representative
collision search must allow different suffix completions or work directly
with complete reduced-code fibers.

**Artifacts.**

- [height-one summary](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722_summary.md)
- [height-one metadata](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722_metadata.json)
- [height-one collisions](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722_collisions.jsonl)
- [height-two summary](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722_summary.md)
- [height-two metadata](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722_metadata.json)
- [height-two collisions](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722_collisions.jsonl)
- [height-one log](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h1_20260722.log)
- [height-two log](../../../../../../working_data/resonant_transfer/rt_reduced_class_collisions_h2_20260722.log)

**Boundary.**  The state equality is sufficient but not necessary for two
complete bridges to share a reduced class.  The result does not establish
injectivity of the complete reduced-code map.

## RT-E5 — Complete reduced-code fiber contrast

**Status: Empirical — exhaustive on the stated finite languages and cycle
length.**

**Question and definitions.**  Enumerate complete endpoint-zero height-two
languages, group their bridges by

```math
\chi_{\mathrm{sh}}(K)
=
[\mathsf U^{-1}\Delta_0(K)]_{D_0},
```

apply the RT-R9 decoder to every unordered code pair with centered distance at
most $2C_2^{\mathrm{sh}}$, and search the exact affine-potential recurrence
for primitive heterogeneous cycles through length 13.

**Domain.**  The three languages are exactly

```math
K_0=K_{u_0}=0,\qquad
0\le K_s\le2,\qquad
K_{s+1}\le K_s+\epsilon_s
```

on $(n_0,u_0)=(27,17)$, $(29,18)$, $(31,19)$, and $(34,21)$.  Their
short-carry bounds are 3, 2, 2, and 2, respectively, and every row satisfies
the no-wrap inequality.  Every legal bridge is enumerated; no sampling is
used.

**Method.**  `tools/probe_rt_reduced_code_fibers.py` uses a legality-aware
depth-first generator rather than scanning all raw interior words.  It
computes losses, codes, cylinder pairs, carries, potentials, and intercepts in
exact integer arithmetic.  For a fixed intercept $q$, the cycle search uses

```math
\delta_j=q+D_0r_j+\mathsf Uc_j,
\qquad
r_{j+1}=r_j+c_j,
\qquad
|c_j|\le C_2^{\mathrm{sh}},
```

and exhausts every primitive return to $r=0$ through length 13.  The three
reproduction commands are recorded in the consolidated summary.

**Finding.**  Every displayed loss is distinct.  The code statistics are:

| Reduced row | Legal bridges | Distinct codes | Non-singleton fibers | Decoder-reaching pairs |
|---|---:|---:|---:|---:|
| $(27,17)$ | 74,709 | 74,522 | 187 | 3,593 |
| $(29,18)$ | 209,034 | 209,034 | 0 | 432 |
| $(31,19)$ | 567,693 | 567,693 | 0 | 184 |
| $(34,21)$ | 2,455,272 | 2,455,272 | 0 | 956 |

At $(27,17)$ every non-singleton fiber has size two.  Its same-fiber loss
differences are $kD_0$, where

```math
k\in\{-16,-12,-8,-4,8,12,16,20,24,28\}.
```

Every decoder-reaching pair on all three rows has nonconstant intercept.  The
exact potential searches find no primitive heterogeneous closure of length
$2\le d\le13$.

**Research significance.**  The $(27,17)$ language is the first completed RT
source language with multiple legal decorated representatives of one reduced
class.  The three larger languages are nevertheless code-injective, so
multiplicity is not controlled by raw language size.  The contrast points
toward reduced-denominator and legal-spectrum structure, while the
$(27,17)$ fibers provide an actual legal lift image for future carry-graph
work.

RT-R13 subsequently places all four rows strictly below the exact
height-two four-quantum closure wall. These remain exact reduced-code
spectrum findings, but none of the fibers can support a heterogeneous
cofactor closure.

**Artifacts.**

- [consolidated summary](../../../../../../working_data/resonant_transfer/rt_reduced_code_fibers_20260722_summary.md)
- [$(27,17)$ fibers](../../../../../../working_data/resonant_transfer/rt_reduced_code_fibers_27_17_20260722_fibers.jsonl)
- [$(27,17)$ metadata](../../../../../../working_data/resonant_transfer/rt_reduced_code_fibers_27_17_20260722_metadata.json)
- [$(29,18)$ metadata](../../../../../../working_data/resonant_transfer/rt_reduced_code_fibers_29_18_20260722_metadata.json)
- [$(31,19)$ metadata](../../../../../../working_data/resonant_transfer/rt_reduced_code_fibers_31_19_20260722_metadata.json)
- [$(34,21)$ metadata](../../../../../../working_data/resonant_transfer/rt_reduced_code_fibers_34_21_20260722_metadata.json)

**Boundary.**  The absence result applies only to height two on the four
displayed rows and to primitive cycles of length at most 13.  It does not
establish that $(27,17)$ is the first row with a non-singleton fiber, that
larger fibers cannot occur, or that no longer heterogeneous cycle closes.

## RT-E6 — Local fiber-equation transfer to $(46,29)$

**Status: Empirical — exhaustive on the stated finite window language.**

**Question and definitions.**  The 187 $(27,17)$ fibers in RT-E5 differ only
inside contiguous windows of lengths 13, 14, or 15.  Test whether a pair of
legal $(46,29)$ bridges can satisfy

```math
\Delta_0(K')-\Delta_0(K)=kD_0
```

while agreeing outside a window at one of those three support lengths. For
$c(0)=0$, $c(1)=2$, $c(2)=3$ and an interior interval
$I=\{a,\ldots,b\}$, define the exact local loss numerator

```math
N_I(K)
:=
\sum_{s=a}^{b}c(K_s)\omega_s^{(0)}
=
4\sum_{s=a}^{b}
\omega_s^{(0)}\left(1-2^{-K_s}\right).
```

**Domain.**  The pass uses every
$I=\{a,\ldots,b\}\subseteq\{1,\ldots,28\}$ of length $13$, $14$, or $15$ on
the height-two reduced row $(46,29)$ and every pair of exterior boundary
heights that admits a common legal prefix and suffix.  This gives $45$
windows and $333$ globally completable boundary cases.

**Method.**  `tools/probe_rt_local_fiber_windows.py` enumerates every legal
internal height word at fixed boundary heights and hashes
$N_I(K)\bmod4D_0$ with exact integer arithmetic.  A residue collision is
reconstructed with one common legal exterior and verified by
$\Delta_0(K')-\Delta_0(K)\in D_0\mathbb Z$.  The method first reproduces all
187 known $(27,17)$ fibers and their exact quotient set.
Reproduction:

```text
screen -dmS rt_local_fibers_46_29 /bin/zsh working_data/resonant_transfer/run_rt_local_fiber_windows_46_29_20260722.zsh
```

**Finding.**  The $(46,29)$ pass examines 16,300,071 legal segment paths.  It
finds zero local residue collisions modulo $4D_0$, hence zero reconstructed
full fibers at support lengths 13--15.

**Decisive control.**  The same local-numerator hash reproduces all $187$
known $(27,17)$ fibers and their exact quotient set before returning zero
collisions on $(46,29)$.

**Research significance.**  The complete $(27,17)$ fiber mechanism does not
transport to the next near-resonant row at its observed support scale.  This
rules out a fixed length-15 local-replacement explanation and moves the open
fiber question toward either growing support, disconnected support, or a
row-specific spectral identity.

RT-R13 subsequently places $(46,29)$ below the exact height-two
four-quantum closure wall. The local noncollision remains an exact fiber
fact, but further enlargement of this mechanism is no longer relevant to
height-two closure.

**Artifacts.**

- [summary](../../../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_summary.md)
- [window census](../../../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_windows.csv)
- [fiber certificates](../../../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_fibers.jsonl)
- [metadata](../../../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722_metadata.json)
- [log](../../../../../../working_data/resonant_transfer/rt_local_fiber_windows_46_29_20260722.log)

**Boundary.**  The result does not test replacement windows longer than 15,
two or more disconnected difference windows, or arbitrary pairs among the
831,061,215 complete height-two bridges on $(46,29)$.
