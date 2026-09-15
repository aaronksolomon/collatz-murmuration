# Lemma 5 Crux Snapshot

Date: 2026-06-18

Purpose: standalone external-review snapshot of the current Lemma 5 crux.
This document does not try to reproduce the full proof sequence.  It states
the reduced compatibility problem, the known approaches, the evidence, and the
reason we may have reached an integer lattice-alignment wall.

## External Review Context

This note is about the accelerated Collatz cycle equation.  A parity word
$w=w_0\cdots w_{n-1}$ records a length-$n$ itinerary under
$C_0(x)=x/2$ and $C_1(x)=(3x+1)/2$, with $u=\sum_t w_t$ odd steps.  The row
$(n,u)$ has positive cycle denominator when $D=2^n-3^u>0$.

For a word $w$, the affine return map has a real cyclic fixed-coordinate
profile $X_t$.  A positive integer cycle would require these coordinates to be
positive integers at every cyclic phase.  The larger proof program compares
such a candidate with the same-row AB word, a balanced/mechanical extremal
word whose minimum is $m_A$ and whose centered heights are
$h_A(t)=X_A(t)-m_A$.

Terms used in this snapshot:

- **AB coordinate:** $A_t=m_A+h_A(t)=\rho^A_t/D$, the comparison coordinate at
  phase $t$.
- **Centered AB stability:** the dangerous near-extremal regime where the word
  has floor comparable to $m_A$ and centered negative AB-envelope defect only
  $O(1/n)$.
- **Triangular address:** a binary least-residue address
  $R=\sum_t\ell_t2^t$ attached to the parity cylinder.  A low address
  $R<2^B$ makes the suffix bits $\ell_t$ vanish for $t\ge B$.
- **Zero-address suffix:** a suffix on which the integer shadow follows the
  ordinary accelerated recurrence with no address correction.
- **Integer shadow:** the integer quotient orbit $q_t$ associated to the low
  triangular address.
- **Suffix residue:** $r_2(s)\pmod {2^L}$ is the unique residue class whose
  first $L$ accelerated parities equal the suffix word $s$.
- **Singleton branch:** a long-suffix size bound upgrades
  $q_b\equiv r_2(s)\pmod {2^L}$ to the exact identity $q_b=r_2(s)$.
- **Hard band / credit width:** $\mathcal B=O(m_A/n)$ is the narrow remaining
  window in which the shadow can sit just below the AB coordinate without
  already forcing centered AB damage.
- **One-cone alignment:** the remaining question of whether the exact
  singleton dyadic residue can also land in the positive-child lattice cone
  inside the $O(m_A/n)$ AB credit window.

## Reviewer Prompt

We have reduced a proof obligation to a dyadic/integer residue trying to align
with an AB/mechanical coordinate.  The key question is whether the reduction
exposes a tractable structure or merely repackages the original Collatz
difficulty.

Please look for:

1. a proof of the transported suffix phase inequality;
2. a reason it is equivalent in hardness to the original problem;
3. a better coordinate or invariant;
4. a route through one of the fallback approaches listed below.

## One-Paragraph Summary

In a large positive-denominator row $(n,u)$, the remaining L5 task is to show
that a legal low-entry, long zero-address suffix cannot place its exact
dyadic residue inside a centered AB active cell.  Local algebra now forces the
hard case to pass through a global low-credit trough whose first mismatch with
the AB word is a positive child.  The same first mismatch gives an
Archimedean small-gap window below the AB coordinate.  The active crux is
therefore a compatibility question: can the transported singleton suffix
residue land in the positive-child lattice and also lie within the
$O(m_A/n)$ credit window below the AB coordinate?

## Definitions

Work in a row $(n,u)$ with positive cycle denominator

```math
D=2^n-3^u>0.
```

Let $\alpha$ be the same-row AB word.  Let

```math
A_t=m_A+h_A(t)=\rho^A_t/D
```

be the AB coordinate at cyclic phase $t$, with $m_A=\rho^A_{\min}/D$.

The integer branch under consideration has:

- low-entry entrance index $b$;
- long zero-address suffix $s$ of length $L$;
- entrance value $q_b$;
- suffix parity-cylinder residue $r_2(s)\pmod {2^L}$.

The long-suffix size bound gives the singleton regime

```math
q_b=r_2(s),
```

not merely the congruence $q_b\equiv r_2(s)\pmod {2^L}$.

Let $M=\min_t q_t$ be the integer shadow minimum and define the hard-branch
credit width

```math
\mathcal B=m_A+\varepsilon m_A-M,
\qquad
\varepsilon=O(1/n).
```

In the hard branch,

```math
\mathcal B=O(m_A/n).
```

Use $\mathcal B$ for credit width; avoid confusing it with any cap-bit
parameter.

## Primitive L5 Target

The proof-facing L5 target is active-cell interval-residue avoidance:

```math
\left\{
x\in\mathbb Z:
x\equiv r_2(s)\pmod {2^L},
x\ \text{satisfies the legal low-prefix window}
\right\}
\cap
\bigcup_{p=0}^{n-1}I_p
=\emptyset.
```

In the singleton branch this becomes

```math
Q(s)=r_2(s)\notin\bigcup_p I_p.
```

The intervals $I_p$ are the one-dimensional active cells obtained after
transporting all centered AB lower-envelope inequalities to the entrance
variable.

## Closed Or Stable Facts

1. **Moving-envelope reduction.**  Each centered AB active cell is an interval
   in the entrance variable.

2. **Raw common-factor route is false.**  Bad interval behavior does not force
   long raw parity agreement with the AB word.  Any automatic/Sturmian route
   must use a derived itinerary, not raw parity words.

3. **Weighted corridor coordinate is exact.**  The slack recurrence has been
   algebraically checked and probe residuals are zero.

4. **Free credit dynamics do not close.**  A standalone recurrence argument
   permits shielding: positive mismatches can build credit before negative
   mismatches spend it.

5. **Global low-credit contact exists.**  In the hard branch, the global
   trough supplies a contact $r$ with

   ```math
   0\le S_r\le\mathcal B.
   ```

6. **Local first-mismatch cone is essentially closed.**  If the corridor
   survives from such a low-credit contact $r$ to its first mismatch $t$, then

   ```math
   (w_t,\alpha_t)=(1,0).
   ```

   Thus the first mismatch is a positive child, and the entrance lies in a
   corresponding dyadic child cone.

7. **One-cone gap equals the interval obstruction.**  The denominator-cleared
   lattice gap at the first positive mismatch is exactly the same obstruction
   as the pulled-back small-$\delta$ interval.

## Active Crux: One-Cone Alignment

Let $r$ be the global low-credit trough/contact and $t$ the first mismatch
after $r$.  The hard corridor requires

```math
0<A_t-q_t\le\mathcal B.
```

Let $R_t$ be the transported positive-child residue class for $q_t$, and let
$o=o_{b,t}$ be the odd count from the entrance $b$ to $t$.  Then

```math
q_t\equiv R_t\pmod {2\cdot3^o}.
```

Define

```math
\Delta_t
=
\min\{\rho^A_t-Dy>0:\ y\equiv R_t\pmod {2\cdot3^o}\}.
```

The one-cone obstruction is

```math
\Delta_t>D\mathcal B.
```

For the asymptotic theorem it would suffice to prove the theorem-scale form

```math
\Delta_t/(D m_A)\ge c_0/n
```

under the full legal low-entry/singleton suffix hypotheses.

## Transported Suffix Form

This is the cleanest current blackboard statement.

Let $v=w_t\cdots w_{b-1}$ be the cyclic segment from the first positive
mismatch $t$ to the entrance $b$.  Let $\ell=|v|$, let $o$ be the odd count in
$v$, and let $c_v$ be the accelerated affine offset, so

```math
q_b={3^o q_t+c_v\over 2^\ell}.
```

In the singleton branch $q_b=r_2(s)$, hence

```math
q_t={2^\ell r_2(s)-c_v\over 3^o}.
```

Substitute into the hard window $0<A_t-q_t\le\mathcal B$ and clear
denominators:

```math
0<
\Gamma_t
=
3^o\rho^A_t-D(2^\ell r_2(s)-c_v)
\le
D3^o\mathcal B.
```

Thus L5 would follow if every sufficiently large legal hard survivor satisfies
either

```math
\Gamma_t\le0
```

or the macroscopic gap

```math
\Gamma_t\ge c_0\,3^o\rho^A_{\min}.
```

This is the suspected integer lattice-alignment wall.

## Selector Normal Form (2026-06-24)

The later L5 pivot from the L1B work and the completed GPT-5.5 review
`l5-selector-separation-equivalence.md` (trace
`2bd9c776a6f047b68ac493122923b3b3`) sharpen this wall into a cleaner tracked
target.  Modulo D1/routing/exits, L5-main is equivalent to a deterministic
selector-avoidance inequality.

Fix an active phase $p$ and transport segment parameters
$(\ell_p,o_p,c_p)$ from $p$ to the low-entry entrance.  Let

```math
B_p=3^{o_p},
\qquad
\beta_p=
\left\lfloor {B_p m_A+c_p\over 2^{\ell_p}}\right\rfloor,
\qquad
r_Q=2^{-\ell_p}c_p\pmod {B_p}.
```

Here $\beta_p$ is the integer AB-floor cap endpoint in the singleton entrance
variable $Q$, and $r_Q$ is the transported admissibility class forced by the
segment.  If $I_p=[\alpha_p,\beta_p]\cap\mathbb Z$ is the active cap interval
and

```math
W_p=\beta_p-\alpha_p+1,
```

then the harmful selector set is

```math
H_p=I_p\cap(r_Q+B_p\mathbb Z).
```

The reduced D2 selector simplifies exactly.  With the earlier notation

```math
d_p=D2^{\ell_p},
\qquad
r_p=B_p\rho^A_{\min}+Dc_p-d_p\beta_p,
```

one has

```math
\tau_p=[-d_p^{-1}r_p]_{B_p}
      =[\beta_p-r_Q]_{B_p}.
```

Therefore

```math
H_p=\varnothing
\Longleftrightarrow
\tau_p\ge W_p
\Longleftrightarrow
[\beta_p-r_Q]_{3^{o_p}}\ge W_p.
```

The theorem-facing L5-main debt can now be stated as:

```math
\Theta_{\mathrm{all}}\le0
\Longrightarrow
\exists p:\ H_p\neq\varnothing
\Longleftrightarrow
\exists p:\tau_p<W_p,
```

under L1-L4 singleton low-entry routing, D1 endpoint dominance, active phase
selection, and absence of the named local exits.  The remaining proof obligation
is then the one-line selector separation

```math
[\beta_p-r_Q]_{3^{o_p}}\ge W_p
```

for every theorem-scope active cell.

This formulation changes the working interpretation.  The narrow band is not
merely a local repayment or hidden-absorber bookkeeping problem.  It is a mixed
Archimedean / $2$-adic / Sturmian selector-separation problem: an AB mechanical
cap endpoint must avoid a transported singleton residue class modulo $3^{o_p}$
at width $O(m_A/n)$.

The row hardness parameter should be

```math
\varepsilon=n-u\log_2 3,
\qquad
\delta={D\over2^n}=1-2^{-\varepsilon},
```

so worst rows are expected among upper convergents and semiconvergents to
$\log_2 3$, not simply large-$n$ rows.  Existing generic tools appear to
classify pieces of this difficulty rather than prove it directly: linear forms
control the size of $D$, Sturmian balance controls active AB geometry, and
mixed approximation frames the near miss, but none directly gives the required
uniform deterministic $O(m_A/n)$ selector exclusion.

Focused work should therefore be:

1. prove the exact L5-main to selector-failure equivalence above;
2. rewrite

   ```math
   \beta_p-r_Q
   =
   \left\lfloor {3^{o_p}m_A+c_p\over2^{\ell_p}}\right\rfloor
   -
   2^{-\ell_p}c_p
   \pmod {3^{o_p}}
   ```

   in pure AB/Sturmian block, gap, and carry coordinates;
3. run a direct selector-gap census on upper convergent and semiconvergent
   rows, tracking $\varepsilon,D,m_A,\beta_p,r_Q,B_p,W_p,\tau_p,\kappa_p$;
4. compare real selector gaps with phase-randomized controls to decide whether
   observed separation is structural AB-vs-$2$-adic behavior or empirical slack.

## Reviewer Pivot: Two-Contact Phase Separation

An independent review agreed that the reduction is not superficial, but warned
that the one-cone target may be too local.  A single transported residue might
hit one narrow AB/mechanical window in synthetic examples.  The stronger
proof-facing route is to force two active contacts in the hard band and
eliminate the hidden singleton phase $r_2(s)$.

If two contacts $i,j$ both satisfy transported hard-window inequalities,

```math
0<\Gamma_i
=
3^{o_i}\rho^A_i
-
D(2^{\ell_i}r_2(s)-c_i)
\le
D3^{o_i}\mathcal B,
```

and

```math
0<\Gamma_j
=
3^{o_j}\rho^A_j
-
D(2^{\ell_j}r_2(s)-c_j)
\le
D3^{o_j}\mathcal B,
```

then multiplying by the opposite powers of $2$ and subtracting removes
$r_2(s)$:

```math
\Xi_{i,j}
:=
2^{\ell_j}3^{o_i}\rho^A_i
-
2^{\ell_i}3^{o_j}\rho^A_j
+
D(2^{\ell_j}c_i-2^{\ell_i}c_j)
=
2^{\ell_j}\Gamma_i-2^{\ell_i}\Gamma_j.
```

The hard-band hypotheses would force

```math
|\Xi_{i,j}|
\le
D\mathcal B
\left(2^{\ell_j}3^{o_i}+2^{\ell_i}3^{o_j}\right).
```

This changes the crux from "why does one dyadic phase miss one AB window?" to
"why can one dyadic phase not shadow two AB active wells at once?"  The needed
companion lemma is contact generation:

```text
one low-credit trough + first positive child
=> second active contact, centered damage, or scale escape.
```

The formatted working program is
`lemma5-two-contact-phase-program.md`.

## High-Level Hope: Unified Pressure

The only plausible proof-closing route now is a unified pressure theorem:

```text
near-perfect AB extremality
+ low-entry dyadic singleton phase
+ positive-child / credit recurrence
=> contradiction.
```

The classical $2$-adic frame of Collatz is already well known.  The newer
ingredient here is the AB/mechanical extremal frame.  The possible
simplification, if one exists, must come from putting these two frames into a
single algebraic object rather than alternating between them.

The current combined objects are:

1. the transported suffix numerator

   ```math
   \Gamma_t
   =
   3^o\rho^A_t-D(2^\ell r_2(s)-c_v);
   ```

2. the one-cone lattice gap

   ```math
   \Delta_t
   =
   \min\{\rho^A_t-Dy>0:\ y\equiv R_t\pmod {2\cdot3^o}\};
   ```

3. the two-contact eliminated numerator

   ```math
   \Xi_{i,j}
   =
   2^{\ell_j}3^{o_i}\rho^A_i
   -
   2^{\ell_i}3^{o_j}\rho^A_j
   +
   D(2^{\ell_j}c_i-2^{\ell_i}c_j);
   ```

4. the carry-mechanical coordinate

   ```math
   K_k=3^{S_k}r_2(s)+c_k-2^kA_{b+k},
   \qquad
   \Phi_k=nS_k-uk;
   ```

5. the reset-free signed-kernel identity

   ```math
   \left(1-\frac{3^u}{2^n}\right)G_r
   =
   \sum_i C_{i+1,r+n}\eta_i(A_i+1/2).
   ```

If none of these combined objects yields a sign, size, or congruence
contradiction, then the reduction is likely a clean reformulation rather than
a proof simplification.

## Hard-Band Scale

The hard band is narrow because all blunt failures have already been excluded.
With theorem-facing $\varepsilon=C_{\mathrm{AB}}/n$, the credit width is

```math
\mathcal B=m_A+\varepsilon m_A-M.
```

The operational probe hard band currently uses

```math
0\le {\mathcal B\over m_A}\le 3\varepsilon
= {3C_{\mathrm{AB}}\over n}.
```

With the current diagnostic gate $C_{\mathrm{AB}}=10$, this is:

| row length $n$ | hard-band upper width $30/n$ |
|---:|---:|
| `89` | `0.3371` |
| `145` | `0.2069` |
| `233` | `0.1288` |
| `377` | `0.0796` |
| `1000` | `0.0300` |
| `10000` | `0.0030` |
| `2^70` | about `2.54e-20` |

Equivalently,

```math
{M\over m_A}
=
1+\varepsilon-{\mathcal B\over m_A}
```

must sit in an $O(1/n)$ neighborhood of the AB minimum scale.  In the refined
global-trough branch one often also has $\varepsilon\lesssim\mathcal B/m_A$,
so $M/m_A$ is near $1$ from below.  This explains why accessible integer
starts look far from the theorem hard case: the proof is forced into a
near-extremizer regime much thinner than the ambient sampled behavior.

## Experimental Reachability Of The Hard Band

This is part of the L5 crux.  The hard band is not only proof-thin; it is also
experimentally hard to reach with plain exact low-entry enumeration.  Existing
records mostly test surrounding control regimes, not the theorem-facing
centered branch.

The current exact low-entry hit rates already decay sharply with row size:

| row | cap | starts | matched | hit rate |
|---:|---:|---:|---:|---:|
| `(89,56)` | `22` | `4,194,303` | `14,895` | `3.55e-3` |
| `(145,91)` | `20` | `1,048,575` | `191` | `1.82e-4` |
| `(233,147)` | `24` | `16,777,215` | `62` | `3.70e-6` |
| `(377,237)` | `24` | `16,777,215` | `0` | `<1.79e-7` 95% zero-hit upper |

The running row `(377,237)`, cap `B=28` calibration was launched specifically
to measure this yield.  Progress in this pass reported the first exact
low-entry match around `96,000,000` starts; through `100,000,000` starts it had
`1` match, with streamed top floor only `0.078185`, below the `0.15` theorem
floor gate.  At the measured rate, caps `B=30` and `B=32` are computationally
feasible but already same-day to day-scale; caps beyond that become multiday.

The harder issue is conditional yield.  The current
ridge-basin/global-pullback rescoring table has `15,148` exact low-entry
records across rows `(89,56)`, `(145,91)`, and `(233,147)`.  None satisfy the
theorem-facing centered gate:

| gate | count |
|---|---:|
| `floor >= 0.15` | `12,966 / 15,148` |
| `nG_A^- <= 10` | `0 / 15,148` |
| both theorem gates | `0 / 15,148` |

The observed centered-defect profile is

```text
nG_A^- min/q50/q90/q99/max =
86.18 / 142.26 / 163.82 / 244.22 / 458.61
```

Thus existing exact records miss the theorem band by nearly an order of
magnitude even at the best observed point.  A crude zero-hit estimate gives

```text
P(theorem gate | exact low-entry record) < 3 / 15148 ~= 1.98e-4
```

at 95% confidence under the sampled regime.  Combining this with the row-377
zero-hit cap estimate suggests that plain exact cap sweeps may have expected
theorem-gate yield below one even around `B=34`, which is already multiday at
current speed.  The detailed back-of-envelope estimate is recorded in
`working_data/l5_long_run_yield_estimate_20260619.md`.

Practical consequence: exact low-entry enumeration should be treated as a
calibration and falsification tool, not the main source of hard-band examples.
The next experimental route should be:

1. use online L5 gate scoring in low-entry enumeration, so long jobs stream
   best `nG_A^-`, floor, $\Theta_{\mathrm{all}}$, and hard-band proximity;
2. use staged exact caps with explicit stop rules, aborting or rerouting if
   best `nG_A^-` remains far above the theorem scale after a large prefix;
3. reverse the sampling direction: generate centered-small or AB-local
   candidates first, then test low-entry, suffix pinning, and phase separation
   afterward;
4. keep two-contact $\Xi_{i,j}$ and carry-mechanical diagnostics attached to
   those targeted records, since broad controls can have degenerate or tiny
   pair invariants outside the theorem band.

The first word-first implementation is
`tools/probe_l5_centered_corridor.py`.  It tests this reversal directly:
generate AB-local words, keep the formal centered hard-band score visible, and
then test the dyadic low-prefix / suffix singleton pin.  On the historical cap
settings with deficit cap `8`, the initial H2 one-swap pass gives:

| row | cap | generated | formal hard-band | singleton low-prefix | centered singleton hits |
|---:|---:|---:|---:|---:|---:|
| `(89,56)` | `22` | `1,849` | `145` | `0` | `0` |
| `(145,91)` | `20` | `4,915` | `179` | `0` | `0` |
| `(233,147)` | `24` | `12,643` | `406` | `0` | `0` |

A depth-4 random-swap control with `5,000` samples per row found only
`4 / 1 / 1` formal hard-band candidates in rows `(89,56)`, `(145,91)`, and
`(233,147)` respectively, again with zero singleton low-prefix hits.

This should be interpreted carefully.  The long-suffix low-window event has
uniform null probability about `2^{-L}`, so zero low-prefix hits among only
thousands of unconditioned AB-local formal candidates is expected unless
AB-locality creates a strong 2-adic bias.  The result is therefore not yet
evidence for the full interval-residue theorem.  It says instead that
unconditioned AB-local centered candidates do not automatically lie on the
dyadic singleton fiber.

The follow-up structured and calibration controls are recorded in
`working_data/l5_centered_corridor_probe_20260619.md`.  Depth-1 neighborhoods
around the best formal seeds still had zero low-window hits, with nearest
misses roughly `66.8`, `122.7`, and `208.9` bits outside the legal low-prefix
window for rows `(89,56)`, `(145,91)`, and `(233,147)`.  A row-89 cyclic-root
scan at stride `8` also had zero low-window hits.  In short-suffix calibration,
where the uniform expected low-window count is order one, random controls did
recover low-window hits.  This supports the review conclusion: the next
targeted probe should condition on the singleton or near-singleton fiber and
measure active-cell interval distance, rather than keep sampling the rare
fiber blindly.

The corresponding proof-facing algebra is now separated in
`lemma5-interval-residue-proof-attempt.md`.  That note is the main formal
target for this route: construct exact active-cell intervals $I_p$, reduce
low-prefix legality to $Q_b+2^L\mathbb Z$, and prove interval-residue
avoidance by direct phase order, one-cone overspend, two-contact elimination,
or a Farkas-style active-cell certificate.

The first exact active-interval probe is recorded in
`working_data/l5_active_interval_probe_20260619.md`.  In the row `(89,56)` H2
front, `1,452` records had nonempty active intervals and none were hit by the
legal progression.  The nearest progression-to-interval miss was only `16.560`
bits, much smaller than the nearest low-prefix-window miss (`69.168` bits).
This makes the proof target sharper: the real formal question is active-cell
phase order at interval scale, not just the rarity of the low-prefix window.
The follow-up endpoint-witness pass found that every nearest miss in this
front is above the active interval and is bounded by the AB cap
$q_p\le m_A$.  At the nearest active endpoint, the return-gate classification
was `second_contact=1,435`, `damage=16`, `no_mismatch=1`; among formal hard
active cells it was `second_contact=144`, `no_mismatch=1`.  The generated
second contact is often dependent: `1,053 / 1,435` generated second contacts
had $\Xi=0$, and formal-hard endpoint pairs had $\Xi/\mathcal B$ only
`0 / 0.0246 / 0.0482 / 0.0632` at min/median/q90/max.  This moves the
two-contact route to a sharper independence problem; existence of a second
contact alone is not enough.  The legal progression still misses the active
cell in this probe.

The row `(145,91)` active-gate pass repeats the pattern.  It found `3,448`
nonempty active-interval records, zero active progression hits, and all
nearest misses above AB cap endpoints.  The return-gate classes were
`second_contact=3,447`, `no_mismatch=1`; `3,332 / 3,447` generated second
contacts had $\Xi=0$.  Across rows `(89,56)` and `(145,91)`, formal generated
second contacts have $\Xi/\mathcal B$ min/median/q90/max
`0 / 0.0212 / 0.0738 / 0.153`.  The current proof target is therefore a
cap-endpoint residue exclusion or an independence selector, not raw contact
generation.

The blackboard formulation makes this exact.  For a contact $i$, define the
entrance cap endpoint

```math
U_i={3^{o_i}\rho_i^A+D c_i\over D2^{\ell_i}}.
```

Then

```math
\Gamma_i=D2^{\ell_i}(U_i-x),
\qquad
\Xi_{i,j}=D2^{\ell_i+\ell_j}(U_i-U_j).
```

Thus $\Xi_{i,j}=0$ means $U_i=U_j$: the contacts lie on the same cap fiber.
The dependent-contact branch must fall back to dyadic cap-residue exclusion,
not two-contact phase separation.

## Side Route: Low-Address Row-Supply Starvation

The high-row hard-band probes show a second possible obstruction before the
one-cone alignment problem.  In the lower-convergent rows where the absolute
hard band can be enumerated, every tested hard-band integer has far too few
odd steps in the first $n$ accelerated iterates.  The useful interpretation is
not stopping-time behavior; it is a low-address parity-cylinder question.

For a parity word $w$ of length $n$, let $R(w)$ be its triangular
parity-cylinder residue modulo $2^n$.  The raw hard band has bit height
$O(\log n)$ on the tested lower-convergent rows, while the exact row event
$|w|_1=u\approx n\log_3 2$ has entropy threshold

```math
n\left(1-H_2(u/n)\right)
\approx
0.05004\,n.
```

This suggests the following possible bypass theorem:

```math
\min\{R(w): |w|=n,\ |w|_1=u\}
\ge 2^{c n}
```

for all sufficiently large near-critical positive-denominator rows, or at
least under the additional centered AB / hard-band hypotheses.  Such a theorem
would exclude the hard band before the L5 one-cone geometry is needed.

Current exact checks:

| row | hard-band bit height | entropy row threshold | exact hard-band row hits |
|---:|---:|---:|---:|
| `(485,306)` | `17` | `24.3` | `0 / 4457` |
| `(24727,15601)` | `28` | `1237` | `0 / 250145` |
| `(125743,79335)` | `33` | `6293` | `0 / 1241899` |
| `(301994,190537)` | `40` | `15113` | sampled `0 / 200000` |

The viability depends on proving a deterministic nonconcentration statement
for the map

```math
w\mapsto R(w)
```

when the high residue bits are fixed to zero.  A pure row-count version may be
too strong and could be equivalent in spirit to difficult Collatz stopping
questions.  The more plausible proof-facing target is narrower:

```text
low triangular address
+ centered AB / hard-band constraints
+ near-critical row count
=> contradiction.
```

This side route is now an active spike, not only a diagnostic.  The first
blackboard split is:

1. **Pure row-supply nonconcentration.**  Prove a lower bound for
   $\min R(w)$ from only $|w|=n$ and $|w|_1=u$.  This is clean but likely
   difficult, because it asks for a deterministic lower-tail theorem for the
   parity-cylinder permutation.
2. **AB-conditioned row-supply nonconcentration.**  Add the actual hard-branch
   hypotheses: centered AB envelope, low-entry singleton, hard-band
   $M=O(m_A)$, and global-low-credit contact.  This is the proof-facing form.
   It may be easier than one-cone alignment if these hypotheses force the
   high zero-address tail to carry an impossible near-critical odd density.

Spike questions:

1. Can the triangular address recurrence force an entropy deficit once all
   bits $B,\ldots,n-1$ vanish with $B=O(\log n)$?
2. Is there a counterexample family of near-critical words with $R(w)$
   subexponential?
3. Do the centered AB / hard-band inequalities add enough structure to make
   the nonconcentration theorem easier than the original L5 one-cone crux?

## Side-Route Spike Read

Date: 2026-06-19

Four read-only review passes converged on the same split.

The pure row-count theorem

```math
\min\{R(w): |w|=n,\ |w|_1=u\}\ge 2^{cn}
```

is plausible as an entropy heuristic but is not currently proof-facing.  From
the triangular-address recurrence alone, low address only says that a
polynomial-height integer realizes a long ordinary accelerated itinerary.  A
deterministic proof that no such integer can sustain near-critical odd density
for $n$ steps would risk becoming a finite-time stopping theorem.

The proof-facing side route is instead the AB-conditioned zero-tail damage
statement:

```text
low triangular address with B=O(log n)
+ near-critical row count
+ centered AB envelope
+ hard-band M/m_A = 1+O(1/n)
=> row-scaled centered damage or scale escape.
```

Equivalently, in contrapositive form:

```text
centered hard-band survivor
=> high triangular address tail.
```

The strongest current target is a zero-tail centered-damage lemma:

```math
\ell_B=\ell_{B+1}=\cdots=\ell_{n-1}=0,
\qquad
G_A^-(w)\le C/n,
\qquad
M/m_A=1+O(1/n)
```

should imply either

```math
G_A^-(w)\gg 1/n
```

after sharpening constants, or

```math
\left|M/m_A-1\right|\gg 1/n.
```

This route is potentially a real bypass only if it is proved at the
address/envelope level, before selecting the first positive-child cone.  If
the proof immediately uses the global-low-credit contact and first mismatch
to force a carry/no-carry decision, it likely collapses back to the
$\Gamma_t/\Delta_t$ one-cone alignment problem.

The blackboard split is therefore:

1. **Fluctuation branch.**  A forced zero-address suffix with large discrepancy
   must cause AB floor loss or $G_A^-\gg1/n$ by a Green/transport estimate.
2. **Balanced branch.**  A low-discrepancy forced zero-address suffix has
   active wells governed by the shadow multipliers $P_t=3^{S_t}/2^t$.
3. **Phase-separation branch.**  The suffix-cylinder phase selected by
   $r_2(s)$ and the low-prefix congruence should put those shadow wells away
   from the AB wells, contradicting centered AB stability.

The missing lemma is the last one: a large-row, AB-conditioned phase-separation
statement for balanced zero-address integer itineraries.  This is narrower
than pure row-supply starvation and more structural than a single one-cone
nearest-neighbor miss.

## AB-Conditioned Side-Route Spike

Date: 2026-06-19

Four additional blackboard passes tested the AB-conditioned route directly.
The conclusion is that this route is real as an auxiliary branch theorem, but
it does not yet bypass the L5 phase wall.

The route overlaps the existing L1B low-entry damage target:

```text
zero-address suffix / forced low-entry integer itinerary
  -> low floor or large centered AB defect.
```

The useful split is:

1. **Suffix upper-gate branch.**  If the zero-tail suffix supplies an upper
   band, the shifted-margin endpoint algebra gives fixed centered damage.  This
   branch is already close to theorem prose in
   `lemma1b-low-entry-damage-spike.md`.
2. **Macroscopic fluctuation branch.**  Let

   ```math
   E_j=\sum_{i<j}(w_i-\alpha_i).
   ```

   A row-scale oscillation of $E_j$ should force centered damage or scale
   escape, but the missing anchoring lemma is:

   ```text
   zero-tail integer recurrence
   + hard-band M/m_A=1+O(1/n)
   + row-scale discrepancy
   => some endpoint of the discrepancy excursion is an O(m_A/n)-active
      word trough away from AB wells.
   ```

   Without this anchor, large discrepancy can be carried through high
   coordinates and repaid later.
3. **Balanced phase branch.**  If discrepancy stays low, the shadow wells are
   governed by the multiplier troughs

   ```math
   P_t=3^{S_t}/2^t.
   ```

   Conditional damage is easy: if an expanded shadow basin hits a high AB
   ridge and the offset spread is small, then $G_A^- > C/n$.  The missing step
   is phase separation: show that the zero-tail/singleton phase cannot align
   the shadow basin with the AB low basin.
4. **Signed-kernel branch.**  With

   ```math
   \sigma_i=
   \begin{cases}
   +1,&(w_i,\alpha_i)=(1,0),\\
   -1,&(w_i,\alpha_i)=(0,1),\\
   0,&w_i=\alpha_i,
   \end{cases}
   ```

   and $G_i=q_i-A_i$, the exact recurrence is

   ```math
   G_{i+1}=c_iG_i+\sigma_i(A_i+1/2),
   \qquad
   c_i\in\{1/2,3/2\}.
   ```

   Around one row,

   ```math
   (1-\lambda)G_r
   =
   \sum_{i=r}^{r+n-1}C_{i+1,r+n}\sigma_i(A_i+1/2).
   ```

   At a hard-band trough, $G_r=O(m_A/n)$, so the route would close if one could
   prove a zero-tail signed-kernel phase-separation bound

   ```math
   \left|
   \sum_i C_{i+1,r+n}\sigma_i(A_i+1/2)
   \right|
   \ge c(1-\lambda)m_A.
   ```

The first-positive local cone remains powerful: from a low-credit trough the
first mismatch is positive and creates an $\Omega(m_A)$ upward excursion.  That
is not a contradiction with the current one-sided centered defect, because the
credit can later be spent by negative mismatches.  If a separate upper-scale
escape lemma were available, this side route would become much stronger.

**Verdict.**  The AB-conditioned route should be kept as a structured pressure
and as the right language for L1B low-entry damage.  As a standalone bypass it
still needs a new global phase-separation invariant.  If the proof of phase
separation immediately selects the first positive mismatch and asks for a
transported residue miss, it has reduced back to the one-cone
$\Gamma_t/\Delta_t$ problem.

## Direct Construction Question

There are two different notions of "constructing a hard-band member."

1. **Constructing a formal interval/residue candidate.**  This is feasible in
   principle: choose an AB phase $t$, a suffix segment $v$, and solve the
   inequalities

   ```math
   0<
   \Gamma_t
   \le
   D3^o\mathcal B
   ```

   together with the dyadic congruence/window conditions.  This can produce
   synthetic lattice-alignment candidates, and it is a good falsification
   tool for the proposed crux.

2. **Constructing an actual Collatz branch candidate.**  This is much harder:
   the candidate must satisfy the full parity word, low-prefix legality,
   zero-address suffix, lift-zero condition, centered-cell inequalities, and
   cyclic closure.  Existing accessible samples do not naturally populate this
   hard band.

So direct construction is possible as a synthetic feasibility search, but not
currently as a reliable way to generate true proof-facing integer starts.

## Visual 1: Proof Dependency Snapshot

```mermaid
flowchart TD
  classDef closed fill:#d9ead3,stroke:#38761d,color:#111
  classDef crux fill:#fce5cd,stroke:#e69138,color:#111
  classDef failed fill:#eeeeee,stroke:#999,color:#444,stroke-dasharray: 5 4
  classDef fallback fill:#d9d2e9,stroke:#674ea7,color:#111

  A["Centered-cell setup<br/>L1-L4 + AB minimax"]:::closed --> B["Primitive target:<br/>active-cell interval-residue avoidance"]:::closed
  B --> C["Weighted corridor<br/>credit width mathcal B = O(m_A/n)"]:::closed
  C --> D["Global trough gives<br/>0 <= S_r <= mathcal B"]:::closed
  D --> E["Local lemma:<br/>first mismatch after r is positive"]:::closed
  E --> F["Positive child cone<br/>for transported q_t"]:::closed
  F --> G["Crux:<br/>cone/lattice must miss<br/>small AB window"]:::crux
  G --> H["Equivalent target:<br/>Delta_t > D mathcal B<br/>or Gamma_t gap"]:::crux
  H --> Z["L5 closes"]:::closed

  R1["Raw parity common factors"]:::failed -. "demoted" .-> B
  R2["Standalone recurrence"]:::failed -. "shielding possible" .-> F
  R3["Raw contact count"]:::failed -. "not independent" .-> G
  G -. "if not tractable" .-> S["Fallback:<br/>signed-kernel cancellation gap"]:::fallback
  S --> Z
```

## Visual 2: Coordinate/Lattice Picture

```text
t-coordinate number line at the first positive mismatch

                         small-delta window
                    [ A_t - mathcal B                 A_t )
--------------------|==================================|--------------------> y
        *           |                 o                |
        y_t^-       |                 y_odd^-          AB coordinate
   nearest point    |          nearest odd point
   in forced        |          below A_t, parity only
   lattice L_t      |

forced lattice: L_t = { y in Z : y == R_t mod 2*3^o }

A_t - y_t^- = Delta_t / D

Compatibility requires Delta_t / D <= mathcal B.
The desired certificate is Delta_t / D > mathcal B.
```

Important visual lesson: the parity-only nearest odd point can be much closer
to $A_t$ than the actual transported singleton residue class.  In current
global-low-credit records, actual/parity is about $113$ to $162$.  Therefore
the missing proof is not "positive child near AB zero" by itself.  It must use
the legal singleton phase $r_2(s)$ and its transport.

## Visual 3: Phase Transport Diagram

```mermaid
flowchart LR
  subgraph Phase["phase / itinerary circle"]
    b(("entrance b"))
    r(("low-credit trough r"))
    t(("first positive mismatch t"))
    b -->|"suffix s gives q_b equiv r_2(s) mod 2^L"| r
    r -->|"corridor survives"| t
    t -->|"segment v: t -> b<br/>ell, o, c_v"| b
  end

  R2["r_2(s) mod 2^L"] --> S["singleton:<br/>q_b = r_2(s)"]
  S --> T["q_t = (2^ell r_2(s)-c_v)/3^o"]
  A["AB coordinate:<br/>A_t = rho_t^A / D"] --> G["Gamma_t"]
  T --> G
  G --> TEST{"0 < Gamma_t <= D 3^o mathcal B ?"}
  TEST -- "yes" --> BAD["possible compatible bad survivor"]
  TEST -- "no: too large" --> OVER["overspend certificate"]
  TEST -- "no: nonpositive" --> SIDE["wrong side of AB phase"]
  OVER --> CLOSE["L5 contradiction"]
  SIDE --> CLOSE
```

## Visual 4: SVG Lattice Sketch

```svg
<svg width="900" height="260" viewBox="0 0 900 260" xmlns="http://www.w3.org/2000/svg">
  <style>
    text { font: 15px monospace; fill: #1f2937; }
    .axis { stroke: #111827; stroke-width: 2; }
    .window { fill: #dbeafe; stroke: #2563eb; stroke-width: 2; }
    .gap { stroke: #dc2626; stroke-width: 3; marker-end: url(#arrow); marker-start: url(#arrow); }
    .credit { stroke: #2563eb; stroke-width: 3; marker-end: url(#arrow); marker-start: url(#arrow); }
    .tick { stroke: #111827; stroke-width: 2; }
    .lattice { fill: #dc2626; }
    .parity { fill: white; stroke: #6b7280; stroke-width: 3; }
  </style>
  <defs>
    <marker id="arrow" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 Z" fill="#dc2626"/>
    </marker>
  </defs>

  <line x1="80" y1="130" x2="830" y2="130" class="axis"/>
  <rect x="510" y="105" width="210" height="50" class="window"/>

  <line x1="510" y1="92" x2="510" y2="168" class="tick"/>
  <line x1="720" y1="92" x2="720" y2="168" class="tick"/>

  <circle cx="330" cy="130" r="7" class="lattice"/>
  <circle cx="675" cy="130" r="8" class="parity"/>

  <line x1="330" y1="185" x2="720" y2="185" class="gap"/>
  <line x1="510" y1="80" x2="720" y2="80" class="credit"/>

  <text x="450" y="88">A_t - mathcal B</text>
  <text x="704" y="88">A_t</text>
  <text x="540" y="136">required window</text>

  <text x="255" y="118">y_t^- in L_t</text>
  <text x="230" y="155">nearest forced lattice point</text>
  <text x="610" y="118">y_odd^-</text>
  <text x="585" y="155">parity-only nearest odd point</text>

  <text x="430" y="75">credit mathcal B</text>
  <text x="430" y="210">Delta_t / D = A_t - y_t^-</text>
  <text x="190" y="235">certificate: Delta_t / D > mathcal B</text>
</svg>
```

## Known Possible Approaches

### 1. Low-Address Row-Supply Starvation

Prove that a polynomial-height hard-band minimum cannot supply a rooted
parity cylinder with $u/n\approx\log_3 2$ under the centered AB / low-entry
singleton hypotheses.

Why it is promising: it would bypass the one-cone lattice-alignment crux by
excluding the hard band before a transported suffix phase has to be analyzed.
It matches the strongest high-row diagnostic signal: hard-band starts are far
below the natural row-supply entropy scale.

Risk: without the AB-conditioned hypotheses, this becomes a broad
deterministic nonconcentration theorem for parity-cylinder residues and may be
as hard as proving that small integers cannot sustain long near-critical odd
density excursions.

Dependencies needed:

- a clean cap lemma converting the hard band to $M<2^{B(n)}$ with
  $B(n)=O(\log n)$, or the relevant theorem-facing polynomial cap;
- the triangular-address equivalence $R<2^B$ iff all high address bits vanish;
- a new inequality showing that zero high triangular tail plus centered AB
  proximity forces either row-count loss, centered-envelope damage, or a
  one-cone gap already large enough to close L5.

### 2. Transported Suffix Phase Inequality

Prove directly that the legal singleton residue satisfies

```math
\Gamma_t\le0
\quad\text{or}\quad
\Gamma_t\ge c_0\,3^o\rho^A_{\min}.
```

Why it is promising: it uses the exact object that seems to create the
observed separation, namely $r_2(s)$ transported back to the first positive
mismatch.

Risk: this may be the full integer lattice-alignment difficulty in new
coordinates.

### 3. One-Cone Lattice Gap

Prove

```math
\Delta_t>D\mathcal B
```

or the uniform lower bound

```math
\Delta_t/(D m_A)\ge c_0>0.
```

Why it is promising: it is equivalent to the observed one-cone interval miss.

Risk: the parity-only child class can be very close to $A_t$, so the proof
must use the full legal low-entry residue, not only local parity.

### 4. Reset-Free Signed-Kernel Gap

Use the full-cycle identity for the normalized slack:

```math
\left(1-\frac{3^u}{2^n}\right)G_r
=
\sum_i C_{i+1,r+n}\eta_i(A_i+1/2).
```

Goal: show the hard branch would require an impossible narrow signed
cancellation with $G_r\in[-\mathcal B,0]$.

Why it is promising: it avoids proving distinct reset density.

Risk: it may require a difficult AB phase/sign-order theorem.

### 5. Distinct Reset-Episode Incompatibility

Show the hard survivor must have two or more independent low-credit reset
episodes, then prove their child cones and small-$\delta$ intervals have empty
legal intersection.

Why it is promising: multiple independent constraints may be much stronger
than the single-cone route.

Risk: raw contact count is not enough; many contacts can collapse to one
child bit.

### 6. Direct Tropical/Farkas Or Cyclic-Numerator Certificate

Work directly with the active-cell intervals $I_p$ and the residue
$r_2(s)$, trying to certify empty intersection without the local cone story.

Why it is promising: it attacks the primitive interval-residue theorem.

Risk: may become a large case/certificate system unless a simple dual
structure appears.

### 7. Derived Automatic/Sturmian Itinerary

Search for a derived itinerary, such as active-cell labels, guard signs,
valuation labels, or contact labels, where dyadic automaticity conflicts with
AB mechanical structure.

Why it is promising: it could connect to known automatic/Sturmian rigidity.

Risk: raw parity agreement is already falsified; the right derived itinerary
may not have enough length or regularity.

### 8. Higher-Row Diagnostics

Use larger rows to see whether the same behavior persists or new regimes
appear.

Why it is useful: it can falsify bad formulations and reveal scale behavior.

Limit: it is not proof-facing.  It cannot close the asymptotic theorem by
sampling.

## Probe Evidence Snapshot

Observed:

- raw AB parity agreement is weak in bad interval records;
- weighted recurrence residuals are exact;
- low-credit first-`01` contacts immediately downcross in sampled records;
- one-cone interval hits are absent in current records;
- actual forced low-entry gaps are much larger than parity-only nearest odd
  gaps in global-low-credit records.

Caveat:

- theorem hard-band groups remain empty in the exact low-entry probes, but
  word-first adversarial cap-residue sampling now reaches non-AB formal-hard
  candidates at rows `(1024,646)` and `(4096,2584)`;
- no-hit data validates coordinates and falsifies naive routes, but does not
  prove the asymptotic obstruction.

Higher-row diagnostic:

- row `(377,237)`, cap `B=24`, exact low-entry enumeration found `0` matched
  records among `16777215` starts;
- row `(377,237)`, cap `B=28`, exact low-entry enumeration found `18`
  low-entry matches among `268435455` starts, but zero records through the
  tested return-quality gates and top floor only `0.095089`;
- row `(1024,646)`, cap-residue adversarial run scored `385` candidates,
  found `2` formal-hard candidates and `39` exact active cap cells, with
  `0` hits and `39 / 39` lifted cap-residue exclusions;
- row `(4096,2584)` cap-residue adversarial run scored `225` candidates,
  found `2` formal-hard candidates and `6` exact active cap cells, with
  `0` hits and `6 / 6` lifted cap-residue exclusions;
- output files are under `working_data/low_entry_language_row377_237_B24_20260618*`
  `working_data/low_entry_language_row377_237_B28_20260619*`, and
  `working_data/l5_adversarial_cap_residue_row*_B24_C8_20260620*`;
- this is only scale-behavior data, not proof evidence.

## What Would Count As Real Progress

Any of the following would be a genuine next step:

1. prove a nontrivial lower bound for $\Gamma_t$ from the exact structure of
   $r_2(s)$ and $c_v$;
2. prove that the legal low-prefix window excludes the small-$\Gamma_t$
   interval;
3. derive the same obstruction from the signed-kernel identity;
4. produce a counterexample or synthetic survivor showing the one-cone crux is
   too weak;
5. identify a derived itinerary with a known rigidity theorem that actually
   applies.

If none of these becomes accessible, the best current interpretation is that
L5 has been cleanly reformulated as an integer lattice-alignment problem, but
not yet simplified enough to prove.
