# $\rho$ Monodromy Work

Status: closed on 2026-07-14; active successor is
[`rho-ll-work.md`](../rho-local-ladder/rho-ll-work.md).  The original seed below is retained as
the historical starting state for this append-only ledger.

This is the active successor ledger to
`rho-weighted-gluing-invariant-work.md`.  That prior ledger remains the
historical record through the weighted-gluing and first affine-monodromy
round.  This file starts from the current reduced program:

```text
terminal-full geometry
-> column-floor baseline/height decomposition
-> constant-slope tau-block affine monodromy
-> cyclic Green kernel
-> scalar forcing-ratio repayment
-> A_q - 2A_r > 0
```

New entries should be appended sequentially at EOF:

```text
## Entry 1: ...
## Entry 2: ...
```

Keep this file focused on the monodromy phase of the $\rho$ local-ladder
proof.  Promote exact proved lemmas, identities, and theorem-facing
reductions to `rho-local-ladder-results-v2.md`.  Keep broad strategy in
`rho-local-ladder-theory-directions.md`, and larger Collatz-cycle connections
in `rho-collatz-connection-directions.md`.

Probe outputs for this ledger should follow repo rules: stream to disk, run
detached under `screen`, and summarize results in `working_data/*.md` with
links to raw CSV/log files.

## Seed Context

The $\rho$ local-ladder theorem is being pursued for primitive / aperiodic
cyclic gap words in positive-multiplier rows.  In gap coordinates,

```math
g=(g_0,\ldots,g_{u-1}),
\qquad
g_i\ge0,
\qquad
\sum_i g_i=z,
```

with row multiplier

```math
\lambda=\frac{2^{u+z}}{3^u}>1.
```

For a plateau-optimized extremal pair $(q,r)$ in a mixed zero-return case,
the main exact repayment target is

```math
A_q-2A_r>0.
```

Earlier ledgers established:

- exact plateau-shift and barycentric transport identities;
- corridor-defect and binary-$E$ coordinates;
- falsity of pointwise local block repayment;
- terminal-full orbitwise defect conservation and residue coverage;
- return-equality rank $m-1$ in the terminal-full branch;
- stabilizer descent when the simultaneous-return set has a nontrivial
  ordinary stabilizer;
- $N=2$ terminal-full pair-mass rigidity and exact weighted-phase closure;
- the known $N=4$ terminal-full exceptional family closes by affine monodromy.

The current branch is no longer a support-only $G(\theta)>0$ problem.
Support dominance can fail in terminal-full cases while exact weighted slack
remains positive.  The remaining work should retain the affine height data.

## Current Coordinate System

For terminal-full orbits, use a baseline/height decomposition

```math
g_i=b_i+h_i-h_{i+1}.
```

The repaired default for probes is the terminal-full column-floor baseline.
Let $S_i$ be the centered walk, $m=\gcd(u,\tau)$, $u=mN$, $\tau=md$, and
let $\beta_s$ be the floor of residue column $s$:

```math
\beta_s=\min_{0\le k<N}S_{s+k\tau}.
```

Set

```math
H_i=S_i-\beta_{i\bmod m},
\qquad
h_i=\max H-H_i,
```

and

```math
b_i=\frac zu+\beta_{i+1\bmod m}-\beta_{i\bmod m}.
```

Then

```math
g_i=b_i+h_i-h_{i+1}.
```

This is the natural baseline for the current monodromy program.  The
canonical constant coboundary $b_i=z/u$ remains useful only as a comparison;
it should not be used to test slope forcing because it makes block slopes
constant by definition.

After conjugation,

```math
Y_i=2^{-h_i}X_i,
```

the one-step affine recurrence is

```math
Y_{i+1}
=
\frac{3}{2^{b_i+1}}Y_i
+
\frac{2^{-h_i}}{2^{b_i+1}}.
```

The correct $\tau$-block recurrence is

```math
Y_{j+1}=A_jY_j+C_j,
\qquad
j\in\mathbb Z/N\mathbb Z.
```

Here $A_j,C_j$ are complete ordinary-order block coefficients from one
$\tau$-orbit point to the next.  Endpoint forcing alone is not block
monodromy.

## Constant-Slope Cyclic Green System

In the column-floor baseline, the $\tau$-block slope is constant.  Let

```math
M_j=\sum_{t=0}^{\tau-1}b_{i_j+t},
\qquad
i_j=i_0+j\tau.
```

Since $b$ is $m$-periodic and $\tau=md$,

```math
M_j
=
d\sum_{s=0}^{m-1}b_s
=
\frac{\tau z}{u}.
```

Therefore

```math
A_j
=
\frac{3^\tau}{2^{\tau+M_j}}
=
\frac{3^\tau}{2^{\tau+\tau z/u}}
=:a
```

is independent of $j$.  The monodromy system is

```math
Y_{j+1}=aY_j+C_j,
\qquad
j\in\mathbb Z/N\mathbb Z.
```

The cyclic Green solution is

```math
Y_j
=
\frac{
a^{N-1}C_j+a^{N-2}C_{j+1}+\cdots+C_{j+N-1}
}{
1-a^N
}.
```

This is now the theorem-facing monodromy object.  The data are:

- one row-determined scalar contraction $a$;
- a positive forcing word $C=(C_0,\ldots,C_{N-1})$;
- a height word $w_j=2^{h_{i_j}}$;
- the distinguished optimized edge $j\to j+1$.

Even-order center/displacement variables remain useful for low-order symmetry
collapses, but they are secondary.  The $N=2$ reflection and known $N=4$
two-center closure are special cases of the constant-slope Green system, not
separate organizing principles.

## Scalar Monodromy Slack

For the optimized transfer

```math
q=i_j,
\qquad
r=i_{j+1}=q+\tau,
```

define

```math
\Gamma_j=w_j-2aw_{j+1},
\qquad
w_j=2^{h_{i_j}}.
```

The normalized slack is

```math
\Phi_j=X_q-2X_r
=
\Gamma_jY_j
-2w_{j+1}C_j.
```

Substituting the cyclic Green formula gives

```math
(1-a^N)\Phi_j=\mathscr S_j,
```

where

```math
\boxed{
\mathscr S_j
=
\left(w_ja^{N-1}-2w_{j+1}\right)C_j
+
\Gamma_j
\sum_{t=1}^{N-1}a^{N-1-t}C_{j+t}.
}
```

The exact local-ladder inequality is

```math
A_q-2A_r
=
D\frac{\mathscr S_j}{1-a^N}+B
>0,
```

or equivalently

```math
D\mathscr S_j+B(1-a^N)>0.
```

The stronger target $\mathscr S_j>0$ gives immediate repayment, but probes
and theorem statements should retain the exact $B$-correction.

Because $q=i_j$ and $r=i_{j+1}$ lie in the same residue column, their column
floors agree.  Hence

```math
h_q-h_r=S_r-S_q=:H,
```

and

```math
\Gamma_j=w_{j+1}(2^H-2a).
```

Thus $\Gamma_j>0$ is governed by

```math
2^{H-1}>a.
```

If $\Gamma_j>0$, define

```math
E_j=\sum_{t=1}^{N-1}a^{N-1-t}C_{j+t}.
```

Then $\mathscr S_j>0$ is equivalent to

```math
\mathcal R_j>\Theta(a,H,N),
```

where

```math
\mathcal R_j=\frac{E_j}{C_j},
\qquad
\Theta(a,H,N)
=
\frac{2-2^Ha^{N-1}}{2^H-2a}.
```

The active proof question is therefore a forcing-ratio repayment problem:
compare the distinguished block translation $C_j$ against the geometrically
weighted translations from the rest of the orbit, especially the predecessor
block $C_{j-1}$.

## Current Data And Tools

Primary probe:

```text
tools/probe_even_affine_monodromy.py
```

Relevant validation run:

```text
working_data/even_affine_monodromy_repaired_panel_20260712.csv
working_data/even_affine_monodromy_repaired_panel_20260712.md
working_data/even_affine_monodromy_repaired_panel_20260712.log
```

The repaired panel used the terminal-full column-floor baseline, included the
known $N=4$ word, and read existing terminal-full census CSVs.  It accepted
four terminal-full even rows, all presentations of the known $N=4$ family.
For all four:

```math
\delta B_j=0,
\qquad
\max_j|\delta B_j|=0.
```

This is now understood as a consequence of column-floor $m$-periodicity:
every $\tau$-block has the same baseline mass.

For the representative

```math
g=(0,2,1,2,2,1,2,2,1,2,0,3),
```

with $u=12$, $z=18$, $\tau=9$, $N=4$:

```math
\Gamma_j=2.8217905133922705>0,
```

and

```math
\mathscr S_j=0.45912612545070536>0.
```

The scalar reconstruction matches the direct normalized slack:

```math
\Phi_{\mathscr S}=0.45912612550637233,
\qquad
\Phi_{\mathrm{direct}}=0.45912612550637238
=
\frac{353725}{770431}.
```

## Current Debts

1. Prove or classify the terminal-full height condition

```math
H\ge1.
```

This would imply $\Gamma_j>0$ because $a<1$.

2. Extend `tools/probe_even_affine_monodromy.py` to record forcing-ratio
   diagnostics:

```math
\mathscr T_j=D\mathscr S_j+B(1-a^N),
\qquad
\mathcal R_j,
\qquad
\Theta(a,H,N),
\qquad
\mathcal R_j-\Theta(a,H,N),
\qquad
\frac{C_{j-1}}{C_j}.
```

3. Determine whether the immediate predecessor block alone repays the
   distinguished block debt:

```math
\frac{C_{j-1}}{C_j}>\Theta(a,H,N).
```

If not, identify which cyclic Green terms provide repayment.

4. Seek a local block comparison theorem for $C_{j-1}$ versus $C_j$ from the
   terminal-full boundary transition across the optimized edge.

5. Promote exact general results to `rho-local-ladder-results-v2.md`; keep
   exploratory notes in this ledger.

## Entry 1: Block-Mass Height and Forcing-Ratio Diagnostics

The next algebraic reduction rewrites the active monodromy debt in directly
measurable block terms.

First, the constant block contraction is

```math
a
=
\frac{3^\tau}{2^{\tau+\tau z/u}}
=
\lambda^{-\tau/u}
=
\lambda^{-d/N},
```

so

```math
a^N=\lambda^{-d}.
```

Thus the Green denominator is

```math
1-a^N=1-\lambda^{-d}>0.
```

The height jump on a $\tau$-block is also a centered block-mass deviation.
Let

```math
G_j=\sum_{t=0}^{\tau-1}g_{i_j+t}.
```

Since

```math
g_i=b_i+h_i-h_{i+1}
```

and every $\tau$-block baseline mass is $\tau z/u$, summing over the block
gives

```math
H_j
=
h_{i_j}-h_{i_{j+1}}
=
G_j-\frac{\tau z}{u}
=
G_j-\frac{dz}{N}.
```

Therefore the height target becomes a block-mass theorem:

```math
H_j\ge1
\Longleftrightarrow
G_j\ge \frac{\tau z}{u}+1.
```

Since $G_j$ is integral, this should be attacked as an integer block-mass
lower bound on the optimized transfer.

The strong normalized repayment identity is

```math
\frac{\mathscr S_j}{w_{j+1}C_j}
=
2^Ha^{N-1}-2
+
(2^H-2a)\mathcal R_j,
```

where

```math
\mathcal R_j
=
\frac{1}{C_j}
\sum_{t=1}^{N-1}a^{N-1-t}C_{j+t}.
```

When $2^H>2a$, the strong target is

```math
\mathcal R_j>\Theta(a,H,N),
\qquad
\Theta(a,H,N)
=
\frac{2-2^Ha^{N-1}}{2^H-2a}.
```

The exact $B$-corrected target has the relaxed threshold

```math
\Theta_{\mathrm{exact}}
=
\Theta
-
\frac{\varepsilon_j}{2^H-2a},
```

with

```math
\varepsilon_j
=
\frac{B(1-a^N)}
{D\,w_{j+1}C_j}.
```

The probe should therefore distinguish:

1. predecessor repayment proves the strong target;
2. distributed Green repayment proves the strong target;
3. the strong target fails but the exact $B$-corrected inequality closes.

The updated probe `tools/probe_even_affine_monodromy.py` now records:

```text
lambda, a_from_lambda, Lambda_from_lambda
G_word, H_word, H_block
C_word, C_predecessor
S_normalized, T_exact_corrected, epsilon_exact
R_forcing, Theta_strong, Theta_exact
R_minus_Theta, R_minus_Theta_exact
predecessor_ratio
min_repayment_k_strong, min_repayment_k_exact
easy_threshold_auto, hard_regime
```

The next data pass should answer whether $H\ge1$ holds in the available
terminal-full records, whether $C_{j-1}$ alone repays, and if not, how many
Green terms are needed.

## Entry 2: First Forcing-Ratio Panel

The requested forcing-ratio diagnostics were added to
`tools/probe_even_affine_monodromy.py` and run against the current terminal-full
panel.

Run artifacts:

```text
working_data/even_affine_monodromy_forcing_ratio_panel_20260712.csv
working_data/even_affine_monodromy_forcing_ratio_panel_20260712.md
working_data/even_affine_monodromy_forcing_ratio_panel_20260712.log
```

The run used the column-floor baseline, included the known $N=4$ word, and
read the existing exact $N=4$ and high-order terminal-full census CSVs.  It
scanned 1411 candidate rows and accepted four terminal-full monodromy rows,
all presentations of the known $N=4$ family.

Counts:

```text
\mathscr S_j>0: 4/4
\mathscr T_j=D\mathscr S_j+B(1-a^N)>0: 4/4
\Phi_j>0: 4/4
\Gamma_j>0: 4/4
predecessor strong sufficient: 4/4
predecessor exact sufficient: 4/4
hard regime: 4/4
```

For the representative

```math
g=(0,2,1,2,2,1,2,2,1,2,0,3),
```

the block-mass and height-deviation words are

```math
G=(15,13,13,13),
\qquad
H=\left(\frac32,-\frac12,-\frac12,-\frac12\right).
```

Thus the optimized block has

```math
H_j=\frac32\ge1.
```

The contraction check agrees with the row formula:

```math
a=\lambda^{-\tau/u}=0.0033183056769597089,
\qquad
a^N=\lambda^{-d}=1.21245480826069\cdot10^{-10}.
```

The strong forcing-ratio quantities are

```math
\mathcal R_j=1.4078834826080278,
\qquad
\Theta=0.7087697995871225,
\qquad
\mathcal R_j-\Theta=0.69911368302090526.
```

The exact $B$-corrected threshold is only slightly lower:

```math
\Theta_{\mathrm{exact}}=0.70851845778049316,
\qquad
\mathcal R_j-\Theta_{\mathrm{exact}}=0.6993650248275346.
```

The immediate predecessor block already repays:

```math
\frac{C_{j-1}}{C_j}
=
1.4047082652623817
>
\Theta.
```

Accordingly,

```text
min_repayment_k_strong = 1
min_repayment_k_exact = 1
```

for all four accepted presentations.

Interpretation: in the known $N=4$ family, repayment is not genuinely
distributed around the whole cyclic Green orbit.  The predecessor block alone
beats the strong threshold.  This makes the next theorem target sharper:
derive a local predecessor-block comparison from terminal-full boundary
geometry.

## Entry 3: Block-Translation Comparison Calculus and N=4 Report

The next algebraic tool is an exact comparison calculus for affine block
translations.  If

```math
U(y)=A_Uy+C_U,
\qquad
V(y)=A_Vy+C_V,
```

then the two orders satisfy

```math
C_{VU}-C_{UV}
=
(1-A_U)C_V-(1-A_V)C_U.
```

Writing the segment fixed points as

```math
P_U=\frac{C_U}{1-A_U},
\qquad
P_V=\frac{C_V}{1-A_V},
```

gives the exchange identity

```math
C_{VU}-C_{UV}
=
(1-A_U)(1-A_V)(P_V-P_U).
```

Thus, for contracting segments, a swap increases translation exactly when the
later segment has the larger affine center.  The one-step specialization with

```math
\alpha_i=\frac{3}{2^{b_i+1}},
\qquad
\beta_i=\frac{2^{-h_i}}{2^{b_i+1}},
\qquad
p_i=\frac{\beta_i}{1-\alpha_i}
```

is

```math
C_{vu}-C_{uv}
=
(1-\alpha_u)(1-\alpha_v)(p_v-p_u).
```

For words differing only by a middle replacement

```math
W_-=LUR,
\qquad
W_+=LVR,
```

the exact cancellation formula is

```math
C(W_-)-C(W_+)
=
A_R\left[(A_U-A_V)C_L+C_U-C_V\right].
```

If $A_U=A_V$, the common context cancels and only the middle translations
remain:

```math
C(W_-)-C(W_+)=A_R(C_U-C_V).
```

This suggests separating the current predecessor route into two smaller
debts:

1. prove a threshold lemma, e.g.

```math
\Theta<1
\Longleftrightarrow
2^{H-1}>\frac{1+a}{1+a^{N-1}},
```

under the active hard-regime assumptions;
2. prove qualitative predecessor dominance $C_{j-1}\ge C_j$ by a local block
comparison.

A new report tool was added:

```text
tools/report_monodromy_block_comparison.py
```

It emits a markdown report plus a state-word CSV for the predecessor
$\tau$-block and distinguished optimized $\tau$-block.  The first run used the
known $N=4$ representative

```math
g=(0,2,1,2,2,1,2,2,1,2,0,3),
\qquad
q=11,\quad r=8,\quad \tau=9.
```

Run artifacts:

```text
working_data/run_monodromy_block_comparison_n4_20260712.zsh
working_data/monodromy_block_comparison_n4_20260712.md
working_data/monodromy_block_comparison_n4_20260712.csv
working_data/monodromy_block_comparison_n4_20260712.log
```

The exact state-word comparison gives:

```text
cyclic_cut_equivalent = no
same_state_multiset = false
common_prefix_len = 0
common_suffix_len = 0
middle_equal_length = true
predecessor_middle_baseline_sum = 27/2
distinguished_middle_baseline_sum = 27/2
middle_equal_slope = true
```

So the optimistic cyclic-cut or adjacent-exchange permutation explanation is
false in the audited column-floor state coordinate.  However, the whole
predecessor-versus-distinguished replacement has equal slope, so the
equal-slope replacement identity is still the right comparison object.

Numerically:

```math
\frac{C_{j-1}}{C_j}=1.4047082652623817,
\qquad
\Theta=0.7087697995871225<1.
```

The updated report also expands the two complete block translations termwise:

```math
C
=
\sum_{t=0}^{\tau-1}
\beta_t\prod_{\ell=t+1}^{\tau-1}\alpha_\ell.
```

For the $N=4$ representative this gives the exact predecessor surplus

```math
C_{j-1}-C_j
=
-\frac{3904625}{16777216}
+\frac{3878381}{16777216}\sqrt2.
```

Its sign reduces to the integer certificate

```math
2\cdot 3878381^2-3904625^2
=
14837581971697
=
23\cdot90679\cdot7114241
>0.
```

Thus $C_{j-1}>C_j$ is exact for the known $N=4$ representative, not merely
floating-point evidence.  The term table shows a regular pattern: the
predecessor terms are dyadic-geometric coefficients times $\sqrt2$, while the
distinguished terms are the corresponding rational coefficients.

Thus, for this presentation, qualitative predecessor dominance
$C_{j-1}\ge C_j$ would already imply the strong repayment target.  The next
proof target should be an equal-slope full-block replacement inequality rather
than a cyclic-cut or state-multiset exchange theorem.

## Entry 4: Forcing-Profile Bottleneck

The current state is now sharply localized.  The affine dynamics are no
longer the obstruction: in column-floor coordinates the terminal-full branch
has

```math
Y_{j+1}=aY_j+C_j,
```

with constant $a$, an exact cyclic Green kernel, and the scalar repayment
inequality recorded above.  The remaining difficulty is the combinatorics of
how terminal-full return geometry constrains the optimized block height

```math
H_j
=
G_j-\frac{dz}{N}
```

and the positive forcing word

```math
(C_0,\ldots,C_{N-1}).
```

The $N=4$ report rules out several coarse explanations for predecessor
dominance in the representative family:

```text
cyclic cut
same state multiset
common prefix / common suffix cancellation
short adjacent-exchange route
```

The block translation depends on the full ordered state word:

```math
C_j
=
\sum_{t=0}^{\tau-1}
\beta_{j,t}
\prod_{\ell=t+1}^{\tau-1}\alpha_{j,\ell}.
```

Thus the actual unresolved bridge is

```math
\text{terminal-full return geometry}
\Longrightarrow
\text{weighted affine forcing inequality}.
```

The useful coordinate change is to combine each summand into a forcing
exponent.  Since

```math
\alpha_{j,\ell}
=
\frac{3}{2^{b_{j,\ell}+1}},
\qquad
\beta_{j,t}
=
\frac{2^{-h_{j,t}}}{2^{b_{j,t}+1}},
```

we have

```math
\beta_{j,t}
\prod_{\ell=t+1}^{\tau-1}\alpha_{j,\ell}
=
3^{\tau-1-t}2^{-E_{j,t}},
```

where

```math
E_{j,t}
=
h_{j,t}+b_{j,t}+1
+
\sum_{\ell=t+1}^{\tau-1}(b_{j,\ell}+1).
```

So

```math
C_j
=
\sum_{t=0}^{\tau-1}
3^{\tau-1-t}2^{-E_{j,t}}.
```

This exponent profile

```math
E_j=(E_{j,0},\ldots,E_{j,\tau-1})
```

is likely a better comparison object than the raw $(b,h)$ state word.  The
next serious proof attempt should look for one of:

```text
coordinatewise exponent domination
prefix domination
single-crossing behavior
majorization / convex-order domination
Abel-summation comparison from cumulative exponent inequalities
```

Two basic diagnostics remain important before overcommitting:

1. test whether the optimized height statement $H_j\ge1$ is actually
   universal in terminal-full records;
2. test whether predecessor dominance $C_{j-1}\ge C_j$ holds beyond the known
   $N=4$ family.

If either fails, the proof must use the weaker exact condition
$2^{H-1}>a$ or the full distributed Green sum $\mathcal R_j$ rather than a
simple predecessor theorem.  If both survive, the exponent-profile comparison
is the natural candidate mechanism.

## Entry 5: First Forcing-Profile Diagnostics

The block-comparison report now records the forcing exponent profile
$E_{j,t}$, exponent differences, term-difference signs, and prefix sums for
the known $N=4$ representative.

Run artifacts remain:

```text
working_data/run_monodromy_block_comparison_n4_20260712.zsh
working_data/monodromy_block_comparison_n4_20260712.md
working_data/monodromy_block_comparison_n4_20260712.csv
working_data/monodromy_block_comparison_n4_20260712.log
```

The direct diagnostics are:

```text
exponent_coordinatewise_predecessor_le = false
exponent_coordinatewise_predecessor_lt_some = true
term_delta_sign_word = +-+++++++
term_delta_single_crossing = false
min_prefix_delta_float = -0.001186299596645253
```

So the $N=4$ representative does not satisfy the simplest exponent-profile
orders:

```text
coordinatewise exponent domination
single-crossing term differences
prefix-positive term differences
```

This is a useful falsification.  The exact predecessor surplus is still
positive:

```math
C_{j-1}-C_j
=
-\frac{3904625}{16777216}
+\frac{3878381}{16777216}\sqrt2
>0,
```

but its mechanism is not a naive Abel/single-crossing comparison.  The sign
pattern has one early negative defect that is repaid by later positive
weighted forcing terms.  The next useful diagnostic should therefore track
tail recovery and richer cumulative inequalities, not just one-crossing or
coordinatewise order.

## Entry 6: Tail Recovery and Height/Baseline Split

The report now splits each forcing exponent as

```math
E_{j,t}
=
h_{j,t}+F_{j,t},
\qquad
F_{j,t}
=
b_{j,t}+1+\sum_{\ell=t+1}^{\tau-1}(b_{j,\ell}+1),
```

and records debt/recovery balances for

```math
\Delta_t
=
3^{\tau-1-t}
\left(2^{-E^-_t}-2^{-E^+_t}\right).
```

For the known $N=4$ representative, the exact output is:

```text
term_delta_sign_word = +-+++++++
debt = 2187/1048576 - 2187/4194304*sqrt2
recovery = -3869633/16777216 + 3869633/16777216*sqrt2
recovery/debt = 70.858615928697688
min_prefix_index = 1
min_prefix = -41553/16777216 + 15309/16777216*sqrt2
min_tail_delta_float = 0.051776695296636893
height_delta_word = [-1/2, 3/2, -1/2, -1/2, -1/2, -1/2, -1/2, -1/2, -1/2]
baseline_tail_exponent_delta_word = [0,0,0,0,0,0,0,0,0]
```

This is the clean structural signal missing from the previous entry.  The
comparison is entirely a height-profile effect:

```math
F^-_t-F^+_t=0
\qquad
\text{for every }t.
```

The predecessor has one boundary height disadvantage

```math
h^-_1-h^+_1=\frac32,
```

which creates the single negative term, while every other position has the
persistent half-unit height advantage

```math
h^-_t-h^+_t=-\frac12.
```

Thus the $N=4$ predecessor dominance is not a generic exponent-profile order,
but a boundary-debt / persistent-height-advantage repayment:

```math
C_{j-1}-C_j
=
-\mathcal D+\mathcal P,
\qquad
\mathcal P>\mathcal D.
```

The next theorem-facing target for this family should be:

```math
\text{terminal-full boundary geometry}
\Longrightarrow
\begin{cases}
F^-_t=F^+_t \text{ along the compared blocks},\\
h^-_t-h^+_t=-1/2 \text{ off a bounded boundary defect},\\
\text{weighted tail recovery exceeds the boundary debt.}
\end{cases}
```

This gives a plausible local proof shape for the $N=4$ family and a concrete
template to test against any future terminal-full records.

## Entry 7: Existing-Data Profile Panel Beyond $N=4$

A batch profile panel was added:

```text
tools/probe_monodromy_profile_panel.py
```

It applies the same predecessor-versus-distinguished forcing-profile
diagnostics to every candidate word in existing terminal-full census CSVs,
streaming one accepted comparison row at a time.

Run artifacts:

```text
working_data/run_monodromy_profile_panel_existing_20260713.zsh
working_data/monodromy_profile_panel_existing_20260713.csv
working_data/monodromy_profile_panel_existing_20260713.md
working_data/monodromy_profile_panel_existing_20260713.log
```

Inputs included the known exact $N=4$ census, the high-order sample, and the
available $m=6,N=8$ and $m=8,N=12$ terminal-full sample/cut/phase datasets.
The run used `--unique` to avoid duplicate candidate words.

Result:

```text
scanned candidate words = 870
accepted terminal-full comparison rows = 4
N counts = {'4': 4}
N > 4 accepted = 0
C_predecessor > C_distinguished = 4/4
Theta < 1 = 4/4
baseline-tail delta all zero = 4/4
```

Interpretation: the requested beyond-$N=4$ profile comparison cannot yet be
made from the current audited datasets.  All accepted local-ladder comparison
records are just the four presentations of the known $N=4$ family.  The
high-order terminal-full census files contain many abstract or candidate
records, but none pass through `build_record` as terminal-full all-active
local-ladder records under the current audit.

Therefore the $N=4$ height-advantage / boundary-debt pattern is stable across
all currently accepted presentations, but it is not yet evidence for or
against higher-$N$ terminal-full branches.  To test beyond $N=4$, we need
either a successful search for audited $N>4$ terminal-full all-active records
or a version of the profile diagnostic that works directly on the abstract
terminal-full census state before conversion to an audited gap word.

## Entry 8: Conversion-Failure Audit and $N=4$ Alignment Check

The $N=4$ baseline-tail equality from Entry 6 was checked directly.  In the
known representative, the compared baseline words are literally identical:

```text
b^- = b^+ = [3/2,3/2,3/2,3/2,3/2,3/2,3/2,3/2,3/2].
```

Thus

```math
F^-_t=F^+_t
```

has no hidden transformed-indexing ambiguity in this case.  The block state
words differ through the height word and the induced gaps, not through the
baseline-tail exponent:

```text
h^- = [1,3/2,1,1/2,1,1/2,0,1/2,0]
h^+ = [3/2,0,3/2,1,3/2,1,1/2,1,1/2]
g^- = [1,2,2,1,2,2,1,2,0]
g^+ = [3,0,2,1,2,2,1,2,2]
```

A conversion-failure audit was added:

```text
tools/probe_monodromy_conversion_failures.py
```

Run artifacts:

```text
working_data/run_monodromy_conversion_failures_existing_20260713.zsh
working_data/monodromy_conversion_failures_existing_20260713.csv
working_data/monodromy_conversion_failures_existing_20260713.md
working_data/monodromy_conversion_failures_existing_20260713.log
```

It scanned all existing terminal-full census/profile files used in the
previous panel:

```text
scanned rows = 928039
```

Grouped classification:

```text
no_integer_solution_or_shift = 921566
build_record_rejected = 2971
nonpositive_multiplier = 1839
imprimitive_or_quotient = 757
not_terminal_full_all_active = 693
accepted_terminal_full_all_active = 213
```

The accepted count is duplicate-inflated by phase/cut/profile rows; the
unique profile panel still reduces these to the four presentations of the
known $N=4$ family.

For the high-order sample specifically, the dominant obstruction is before
the local-ladder audit:

```text
terminal_full_transversal_census_high_order_m14_N24_sample:
  no_integer_shift = 124070
  aperiodic_constant_B_pre_plateau_survivor/build_record_rejected = 393
  aperiodic_constant_B_pre_plateau_survivor/not_terminal_full_all_active = 3
  valid_imprimitive = 332
  valid_imprimitive/nonpositive_multiplier = 2
```

Interpretation:

```math
\text{no accepted }N>4\text{ profile rows}
\neq
\text{higher-}N\text{ monodromy failure}.
```

The data pipeline is blocked mostly at integer-shift / complete-gap-word
realization.  Current high-order files do not contain enough ordered
$(b_{j,t},h_{j,t})$ or affine coefficient data to run the forcing-profile
comparison directly on abstract rows.  To test $N>4$ repayment, the next
instrumentation should be inside the abstract terminal-full census generator:
emit the ordered column/block height data, baseline-tail exponents, and
distinguished/predecessor block labels before requiring an integer gap-word
realization.

## Entry 9: Abstract-State Profile Probe

A new probe was added to compute monodromy profile diagnostics directly on
abstract terminal-full transversals, before the integer gap-word gate:

```text
tools/probe_abstract_monodromy_profiles.py
```

For each row with $(m,N,d,\zeta)$ it reconstructs the rational return-system
solution, applies a common rational nonnegative shift, builds the column-floor
decomposition, and compares the natural abstract predecessor block against
the natural abstract distinguished block at $q=0$.

Run artifacts:

```text
working_data/run_abstract_monodromy_profiles_existing_20260713.zsh
working_data/abstract_monodromy_profiles_existing_20260713.csv
working_data/abstract_monodromy_profiles_existing_20260713.md
working_data/abstract_monodromy_profiles_existing_20260713.log
```

The run sampled up to 200 rows per source/stage from the existing high-order
and smaller terminal-full census files.

Counts:

```text
profile rows = 886
N counts =
  N=3: 414
  N=4: 54
  N=5: 14
  N=6: 52
  N=7: 13
  N=8: 32
  N=9: 210
  N=10: 33
  N=11: 11
  N=12: 3
  N=13: 4
  N=14: 10
  N=15: 2
  N=16: 6
  N=17: 4
  N=18: 5
  N=19: 2
  N=20: 5
  N=21: 2
  N=22: 8
  N=23: 2
```

Main signal:

```text
baseline-tail delta all zero = 886/886
C_predecessor > C_distinguished = 632/886
```

Thus the baseline-tail equality observed in the concrete $N=4$ model appears
to be an abstract terminal-full identity in this sampled panel:

```math
F^-_t-F^+_t=0
```

for every sampled rational profile.  This strongly suggests that the forcing
comparison really reduces to the height-difference word in abstract
terminal-full coordinates.

However, qualitative predecessor dominance is not universal on these rational
abstract profiles:

```text
negative C_{j-1}-C_j rows = 254/886
```

Breakdown by stage:

```text
no_integer_shift: 377/600 positive
aperiodic_constant_B_pre_plateau_survivor: 160/187 positive
valid_imprimitive: 79/82 positive
valid_nonpositive_multiplier: 14/14 positive
aperiodic_constant_B_full_plateau_survivor: 2/3 positive
```

The failures are especially common among `no_integer_shift` rational
profiles.  Some pre-plateau and imprimitive rational profiles also fail.

Important caveat: this abstract probe compares the natural translated edge
$q=0\to\tau$ in the abstract coordinate system.  For rows that later realize
as concrete gap words, the theorem-facing edge is the plateau-optimized
audited pair, which may be a rotated or otherwise selected edge.  Therefore
negative abstract predecessor dominance is not a counterexample to the
local-ladder target.

Current interpretation:

1. The baseline-tail equality is now a serious structural candidate.
2. Predecessor dominance requires either the correct optimized edge selection
   or additional legality/realizability filters.
3. The next reinstrumentation should add optimized-edge labels or a
   plateau-edge selector to the abstract profile generator, so the profile
   comparison is made on the theorem-facing edge rather than the default
   abstract edge.

## Entry 10: Abstract Edge Audit and Plateau-Survivor Cases

A new all-edge abstract probe was added:

```text
tools/probe_abstract_monodromy_edges.py
```

It reconstructs each abstract terminal-full profile as in Entry 9, but then
tests every edge $q\mapsto q+\tau$ rather than only the default edge $q=0$.
For each edge it records whether $q$ is a global lower-plateau point, whether
$q+\tau$ is a global upper-plateau point, the forcing comparison
$C_{\mathrm{pred}}-C_{\mathrm{dist}}$, and the baseline-tail difference word.

Focused run on the full-plateau survivor stage:

```text
working_data/abstract_monodromy_edges_full_plateau_20260713.csv
working_data/abstract_monodromy_edges_full_plateau_20260713.md
```

Counts:

```text
selected abstract rows = 4
emitted edge rows = 48
plateau edges = 12
plateau edge C_pred > C_dist = 8/12
baseline-tail delta all zero = 48/48
```

The apparent “three-case” plateau-survivor issue is therefore an edge-selection
issue, not an immediate row-level obstruction.  In the $N=4$ full-plateau
survivor presentations, multiple plateau edges can occur in the same abstract
row.  They realize three recurring forcing-difference profiles:

```text
strong positive:  C_pred - C_dist ~=  0.0941892868, ratio ~= 1.4047082653
weak positive:    C_pred - C_dist ~=  0.0179967094, ratio ~= 1.0634782640
negative:         C_pred - C_dist ~= -0.0298214944, ratio ~= 0.8734145171
```

Thus a raw lower-to-upper plateau edge is not enough to identify the
theorem-facing edge.  The known concrete $N=4$ proof comparison corresponds to
the strong positive profile, but the same abstract survivor family also has
negative plateau edges under other presentations/cuts.

A broader all-edge run was then made over the existing abstract profile panel:

```text
working_data/run_abstract_monodromy_edges_existing_20260713.zsh
working_data/abstract_monodromy_edges_existing_20260713.csv
working_data/abstract_monodromy_edges_existing_20260713.md
working_data/abstract_monodromy_edges_existing_20260713.log
```

Counts:

```text
selected abstract rows = 395
emitted edge rows = 8765
C_pred > C_dist = 5780/8765
baseline-tail delta all zero = 8765/8765
plateau edges = 1354
plateau edge C_pred > C_dist = 1034/1354
```

The baseline-tail equality survived every edge in this larger scan:

```math
F^-_t-F^+_t=0.
```

This is now the strongest structural signal from the monodromy probes.  It
appears independent of the chosen edge and should be treated as a candidate
identity of the abstract terminal-full coordinate system.

By contrast, qualitative predecessor dominance is not universal on the broad
rational abstract space, even after requiring the edge to run from a global
lower plateau point to a global upper plateau point.  Negative plateau edges
occur in `no_integer_shift`, some pre-plateau, and some imprimitive rows.
Therefore the current data rules out the overly broad claim

```math
\text{plateau edge}\Longrightarrow C_{\mathrm{pred}}>C_{\mathrm{dist}}.
```

The next target is sharper: add the actual plateau-optimization selector to
the abstract edge audit.  The probe should record, for each plateau edge,
the quantities that choose the theorem-facing pair, especially the lower
plateau maximizer and upper plateau minimizer conditions that define the
optimized $(q,r)$.  Only then should the monodromy forcing comparison be
interpreted as evidence for or against the local-ladder branch.

Current routing:

1. Baseline-tail equality is promoted to the main candidate identity.
2. Raw predecessor dominance is demoted to an edge-selected statement.
3. The immediate data debt is to distinguish arbitrary plateau edges from
   plateau-optimized edges in the abstract monodromy panel.

## Entry 11: Plateau-Selector and Green-Margin Audit

The all-edge abstract probe was extended with the actual plateau-optimization
selector and the distributed Green ratio from Result 13 of
`rho-local-ladder-results-v2.md`.

Added fields include:

```text
q_is_lower_optimizer
r_is_upper_optimizer
optimized_pair_edge
opt_q, opt_r
q_log_A, r_log_A
lower_A_gap, upper_A_gap
green_R, green_Theta, green_margin
gamma, gamma_positive
```

Here the selector is computed by the theorem-facing rule:

```math
q\in\arg\max_{S_i=\min S} A_i,
\qquad
r\in\arg\min_{S_i=\max S} A_i.
```

For rational abstract rows, $A_i$ is evaluated as the corresponding real
weighted sum on the reconstructed profile.  For legal integer rows this is
the same selection rule used by the existing local-ladder audit.

Run artifacts:

```text
working_data/run_abstract_monodromy_edges_selector_full_plateau_20260713.zsh
working_data/abstract_monodromy_edges_selector_full_plateau_20260713.csv
working_data/abstract_monodromy_edges_selector_full_plateau_20260713.md
working_data/abstract_monodromy_edges_selector_full_plateau_20260713.log

working_data/run_abstract_monodromy_edges_selector_existing_20260713.zsh
working_data/abstract_monodromy_edges_selector_existing_20260713.csv
working_data/abstract_monodromy_edges_selector_existing_20260713.md
working_data/abstract_monodromy_edges_selector_existing_20260713.log

working_data/run_abstract_monodromy_edges_selector_panel_20260713.zsh
working_data/abstract_monodromy_edges_selector_panel_20260713.csv
working_data/abstract_monodromy_edges_selector_panel_20260713.md
working_data/abstract_monodromy_edges_selector_panel_20260713.log
```

Focused full-plateau survivor result:

```text
selected abstract rows = 4
emitted edge rows = 48
plateau edges = 12
plateau edge C_pred > C_dist = 8/12
plateau edge Green R > Theta = 12/12
optimized pair edges = 4
optimized pair C_pred > C_dist = 4/4
optimized pair Green R > Theta = 4/4
optimized Gamma-positive Green R > Theta = 4/4
baseline-tail delta all zero = 48/48
```

This resolves the apparent small full-plateau ambiguity from Entry 10.  The
same $N=4$ survivor family has negative raw plateau edges, but the
plateau-optimized edge is always the strong positive profile in the focused
panel.  Moreover every plateau edge in this small full-plateau panel satisfies
the weaker distributed Green inequality, even when predecessor dominance is
negative.

Conservative existing-panel selector result:

```text
selected abstract rows = 133
emitted edge rows = 2593
plateau edges = 392
plateau edge C_pred > C_dist = 310/392
plateau edge Green R > Theta = 372/392
optimized pair edges = 53
optimized pair C_pred > C_dist = 51/53
optimized pair Green R > Theta = 53/53
optimized Gamma-positive Green R > Theta = 53/53
baseline-tail delta all zero = 2593/2593
```

Larger selector panel:

```text
selected abstract rows = 603
emitted edge rows = 13811
plateau edges = 2157
plateau edge C_pred > C_dist = 1530/2157
plateau edge Green R > Theta = 1972/2157
optimized pair edges = 153
optimized pair C_pred > C_dist = 148/153
optimized pair Green R > Theta = 150/153
optimized Gamma-positive Green R > Theta = 150/150
baseline-tail delta all zero = 13811/13811
```

The three optimized-pair Green failures in the larger panel are all
`no_integer_shift` rational artifacts with $\Gamma<0$:

```text
(m,N,d) = (3,9,1)
zeta = [0,0,0], [0,0,8], [0,8,8]
H = 16/9
gamma ~= -0.82325761198
green_margin ~= -1307.4680741
```

Thus they do not contradict the Result 13 branch, which explicitly assumes
$\Gamma_j>0$.  After enforcing $\Gamma>0$, every optimized-pair edge in the
larger selector panel satisfies the distributed Green inequality:

```math
\mathcal R_j>\Theta(a,H,N).
```

Current interpretation:

1. Baseline-tail equality remains universal in the tested abstract edge panel.
2. Raw predecessor dominance remains useful but too strong:
   optimized $\Gamma>0$ edges still have predecessor misses (`148/150`).
3. The distributed Green inequality is the correct current target:
   optimized $\Gamma>0$ edges satisfy it in the full selector panel (`150/150`).
4. The remaining data/proof debt is to explain why plateau optimization plus
   $\Gamma>0$ forces the Green margin, while predecessor dominance may fail.

## Entry 12: Ledger Transition And Exact Cleanup

This monodromy-phase ledger closes here.  Its active successor is
[`rho-ll-work.md`](../rho-local-ladder/rho-ll-work.md), and the current strategy is
[`rho-ll-directions.md`](../rho-local-ladder/rho-ll-directions.md).

Three exact consequences of the completed reduction were promoted to
[`rho-local-ladder-results-v3.md`](../rho-local-ladder/rho-local-ladder-results-v3.md):

1. $m$-periodicity of the column-floor baseline and $\tau=md$ prove the
   baseline-tail equality for every aligned $\tau$-block, giving one common
   positive height kernel.
2. Terminal-full barrier slack reduces exactly to active height repayment
   minus zero-return debt.
3. Orbit conservation gives $H=2p/N$ and the exact criterion
   $\Gamma>0\Longleftrightarrow2p+d\log_2\lambda>N$.

The next ledger begins with selector-duality certificates, the common
separable height-kernel form, canonical low-slack profiles, and exact
classification of the nonpositive-$\Gamma$ region.  RLL remains a structural
comparison layer inside IA; no ladder path is asserted to preserve integer
admissibility.
