# Step 3 Algebraic Formulation Spike

Date: 2026-06-16

Status: first proof-facing algebraic formulation attempt after the
integer-supply summary.  This is intentionally sharper and less historical
than `step3-integer-supply-summary.md`.  Broad background literature and
importable machinery are tracked in `step3-algebraic-literature-scan.md`.

Forward pointer: the closure-cocycle path extracted from this spike is now
tracked as a standalone proof sequence in
`step3-closure-cocycle-proof-sequence.md`.  Treat this document as the
derivation log and the closure-cocycle note as the forward theorem program.

## Purpose

The Step 3 data now points to a specific obstruction:

```text
AB-local high-floor / low-Green danger exists abundantly in symbolic word
space, but its parity-cylinder lift is at row scale.

Actual integer-supplied near-return windows live at low cylinder entry, and
their accessible AB floor is much lower.
```

The next task is not another broad data scan.  It is to translate this
obstruction into algebraic objects and identify which parts are tractable.

The biggest unknown remains the exact coupling:

```math
T_w(x)-x=\frac{\rho_w-D_{n,u}x}{2^n}.
```

This identity couples:

- the parity-cylinder residue $r_w$;
- the cyclic numerator $\rho_w$;
- the row constants $2^n$ and $3^u$ through $D_{n,u}=2^n-3^u$;
- and the AB floor geometry of the word $w$.

The hard question is:

```text
Why should low-entry near-return solutions to this equation fail to have
AB-local floor geometry?
```

## Basic Objects

Fix a row $(n,u)$ with $D_{n,u}=2^n-3^u>0$.  A word
$w=(w_0,\dots,w_{n-1})\in\{0,1\}^n$ with $\sum_i w_i=u$ defines the accelerated
affine map

```math
T_w(x)=\frac{3^u x+\rho_w}{2^n}.
```

The numerator has the explicit odd-position expansion

```math
\rho_w
=
\sum_{\substack{0\le i<n\\ w_i=1}}
2^i 3^{u-1-s_i},
```

where $s_i=\sum_{j<i} w_j$ is the number of earlier odd steps.

The parity-cylinder residue $r_w$ is the unique residue modulo $2^n$ whose
positive lifts realize the word $w$:

```math
x\equiv r_w \pmod {2^n}.
```

Equivalently, $r_w$ is the length-$n$ prefix of the inverse $2$-adic coding map
for the accelerated Collatz dynamics.  Starts realizing $w$ are

```math
x=r_w+k2^n,\qquad k\in\mathbb Z.
```

The fixed point of the affine map is

```math
x^*_w=\frac{\rho_w}{D_{n,u}}.
```

The AB floor ratio $F_A(w)$ is the AB-normalized minimum cyclic reciprocal
prefix weight / lower-envelope floor.  Exact Green/cocycle coordinates record
how the cyclic fixed-coordinate profile of $w$ differs from the AB profile.

## Eliminating The Start Variable

Substitute the cylinder lift $x=r_w+k2^n$ into the near-return numerator:

```math
E_w(k)
=
\rho_w-D_{n,u}(r_w+k2^n).
```

Then

```math
T_w(x)-x=\frac{E_w(k)}{2^n}.
```

The near-return quality condition $Q$ can be written approximately as

```math
|E_w(k)| \le 2^{n-Q} x.
```

This is the first useful reduction.  The word-level near-return problem is an
inhomogeneous one-dimensional lattice approximation problem:

```text
find $k$ such that $\rho_w$ is close to $D_{n,u}(r_w+k2^n)$.
```

When the entry bound is genuinely below row scale, $B<n$, the lift must be
the base residue lift:

```math
\log_2 x\le B<n
\quad\Longrightarrow\quad
k=0,\quad x=r_w.
```

So the low-entry near-return set reduces to the exact slice

```math
\mathcal S_0(n,u,B,Q)
=
\left\{
w:
\begin{array}{l}
|w|=n,\ \sum_i w_i=u,\\
0<r_w<2^B,\\
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
\end{array}
\right\}.
```

This is the clean algebraic target.  It removes the existential integer start
and replaces it with two word functionals:

```text
w -> r_w       2-adic cylinder address
w -> rho       affine numerator / fixed point
```

The hard part is now visible:

```text
How does the simultaneous constraint
  r_w small and rho approx D_{n,u} r_w
restrict the AB lower-envelope floor F_A(w)?
```

## Phase, Entry, And Return Quality

The cylinder phase used in the last probe was

```math
\phi(w)=
\operatorname{dist}\left(\frac{x^*_w-r_w}{2^n},\mathbb Z\right).
```

Let $x=r_w+k2^n$ be the nearest lift to $x^*_w$.  Then

```math
|x^*_w-x|=2^n\phi(w),
```

and

```math
|T_w(x)-x|
=
\frac{D_{n,u}}{2^n}|x^*_w-x|
=
D_{n,u}\phi(w).
```

Ignoring the harmless distinction between $x$ and $\min(x,T_w(x))$ in the
relative return denominator, the return bits satisfy

```math
Q(w,x)
\approx
-\log_2 D_{n,u}
-\log_2\phi(w)
+\log_2 x.
```

Equivalently,

```math
\text{phase bits}+\text{entry bits}
\approx
\log_2 D_{n,u}+Q(w,x).
```

For a fixed row, $\log_2 D_{n,u}+Q$ is essentially $n$ in the observed
near-neutral rows.  This explains the empirical law:

```math
\text{phase bits}+\text{entry bits}\approx n.
```

This looks tractable.  Phase is probably not a new primitive.  It is the
dual coordinate to entry under the near-return equation.

## Tractable Parts

### A. Exact Low-Entry Reduction

For $B<n$:

```math
x=r_w+k2^n,\quad \log_2 x\le B
\quad\Longrightarrow\quad
k=0.
```

So every low-entry supplied word is governed by

```math
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w.
```

This should be promoted to the first formal lemma.  It is elementary but
important because it removes a misleading degree of freedom.

### B. Exact Phase-Entry-Return Identity

For any selected lift $x=r_w+k2^n$,

```math
|T_w(x)-x|
=
\frac{D_{n,u}}{2^n}|x^*_w-x|.
```

Thus phase, entry, and return quality are algebraically tied.  A precise
version should use the exact relative denominator from the code:

```math
Q(w,x)
=
-\log_2
\left(
\frac{|T_w(x)-x|}{\min(x,T_w(x))}
\right).
```

This lemma should explain why the data sees high phase exactly when entry is
low for supplied rows.

### C. Triangular 2-Adic Residue Recurrence

The residue $r_w$ is not arbitrary.  It is generated bit-by-bit by the parity
constraints.  If $x_j$ is the value after $j$ accelerated steps, then

```math
x_j=\frac{3^{s_j}x+\alpha_j(w)}{2^j},
```

and the condition $x_j\equiv w_j\pmod 2$ determines the next bit of $r_w$.
Here $\alpha_j(w)$ is the affine offset contributed by the first $j$ steps,
not the full cyclic numerator.

Equivalently:

```math
3^{s_j}r_w+\alpha_j(w)\equiv w_j2^j \pmod {2^{j+1}}.
```

This gives a triangular $2$-adic system.  Low entry $r_w<2^B$ means the high
bits of this triangular solution vanish.  That should be expressible as a
finite family of congruence constraints on suffix parity after the first $B$
residue bits.

This is tractable algebraically, though possibly complex combinatorially.

### D. Explicit $\rho$ As A Weighted Odd-Position Sum

The numerator has the exact expansion:

```math
\rho_w
=
\sum_{w_i=1} 2^i3^{u-1-s_i}.
```

This makes $\rho_w$ a positive weighted statistic of odd-step positions.
AB-like floor geometry corresponds to well-distributed reciprocal-prefix mass
and a high cyclic lower envelope.  The hard implication is not yet clear, but
the object is explicit enough to attack.

### E. Green / Lower-Envelope Coordinates

The AB floor is already represented by exact cyclic coordinates:

```math
Y_w(j)=\frac{\rho_{w,j}}{D_{n,u}},
```

with floor

```math
\min_j Y_w(j).
```

The difference $Y_w-Y_A$ is an exact cocycle defect.  The H2/H4 work says this
defect has structured Green response under local word moves.  That gives a
candidate way to convert low-entry constraints into floor loss:

```text
low-entry + near-return
  -> constrained signed cocycle defect
  -> forced lower-envelope loss.
```

This is less immediately tractable than A-D, but it is the most theorem-facing
route.

## The Hard Coupling

The real unknown is the joint equation:

```math
\rho_w \approx D_{n,u}r_w.
```

Both sides are word functionals, but they come from different structures:

- $\rho_w$ is an archimedean weighted sum over odd positions;
- $r_w$ is a $2$-adic triangular address;
- $F_A(w)$ is a cyclic lower-envelope statistic;
- $D_{n,u}$ fixes the row slope.

The current data says that high $F_A(w)$ is easy if we ignore $r_w$.  AB-local
words have $F_A(w)$ near 1 and low Green/mass loss, but their $r_w$ is near
row scale.  Low $r_w$ and high $Q$ are easy for supplied integer windows, but
then $F_A(w)$ is much lower.

So the target statement is a frontier inequality, not a scalar classifier:

```math
r_w<2^B,\quad
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
\quad\Longrightarrow\quad
F_A(w)\le \Theta(n,u,B,Q).
```

The proof difficulty is that nothing currently gives a direct monotone
relation

```text
small r_w + small rho-D_{n,u}r_w -> low AB floor.
```

The relation is likely mediated through the cyclic distribution of prefix
mass.

## Candidate Proof Routes

### Route 1: Low-Entry Word Automaton

Since $r_w<2^B$, the word is the first $n$ parity symbols of some start
$x<2^B$.  For fixed $B$, the set of possible starts is finite and the words
are generated by actual integer trajectories.

Potential theorem shape:

```math
\sup_{w\in \mathcal S_0(n,u,B,Q)} F_A(w)
\le
\sup_{1\le x<2^B} F_A(W_n(x)).
```

Then prove a row-asymptotic ceiling for words generated by bounded starts.

Why this may help:

- it removes the abstract residue map;
- it turns low entry into actual forward dynamics from small starts;
- it aligns with supplied windows.

Why it may fail:

- for cycle work, $B$ may grow with row;
- the parity words of small starts can still be complex;
- near-return windows may appear as sliding windows, not necessarily from
  the original trajectory start.

### Route 2: Congruence-Sum Incompatibility

Use the exact formulas for $\rho_w$ and $r_w$ to prove that AB-like words have
$r_w$ large unless $\rho_w-D_{n,u}r_w$ is large.

Potential theorem shape:

```text
if F_A(w) is close to 1 and Green/mass loss is small, then either
  r_w >= 2^{n-C}
or
  |rho - D_{n,u} r_w| is too large for return quality Q.
```

This is closest to the current data.

Why this may help:

- it targets AB-local danger directly;
- high-row symbolic scans show this separation strongly;
- it could avoid proving a full low-entry floor law for all words.

Why it may fail:

- "AB-like" needs a theorem-capable definition;
- rare non-AB-like high-floor words could evade the local model;
- the relation between $2$-adic residue size and Green floor is subtle.

### Route 3: Green Source Cone

Express the defect $Y_w-Y_A$ as a source vector.  Try to show low-entry
near-return words lie in a cone $C_{\text{int}}(B,Q)$ separated from the
low-energy AB-local cone.

Potential theorem shape:

```math
S(w)\in C_{\text{int}}(B,Q)
\quad\Longrightarrow\quad
\min_j Y_w(j)
\le
\min_j Y_A(j)-\Delta(n,u,B,Q).
```

Why this may help:

- it uses the H2/H4 structured response work;
- it is the most directly connected to AB floor;
- it can potentially absorb locality corrections.

Why it may fail:

- defining $C_{\text{int}}(B,Q)$ cleanly may be as hard as the original
  problem;
- current Green/mass features are not enough by themselves;
- cone separation may require many generators or a moving barrier boundary.

### Route 4: Fixed-Point / Cylinder Phase Counting

Use phase-entry-return identity to count or bound words whose fixed point lies
unusually close to a low residue cylinder.

Potential theorem shape:

```text
high-floor words have near-random cylinder phase relative to low-entry
residue classes, so the high-phase/low-entry tail is exponentially sparse.
```

Why this may help:

- phase has clean algebra;
- high-row symbolic scans show AB-local danger has ordinary phase;
- it may produce a counting theorem before a full floor theorem.

Why it may fail:

- random phase is not enough for Collatz; we need deterministic exclusion or
  a rigorous counting bound matched to integer supply;
- every finite word has some cylinder lift, so the statement must be
  carefully conditioned on low entry and return quality.

## Minimal Lemmas To Prove First

### Lemma 1: Low-Entry Slice

If $B<n$ and a positive start $x$ realizing $w$ has $\log_2 x\le B$, then
$x=r_w$.  Hence the low-entry near-return condition is exactly

```math
0<r_w<2^B,\qquad
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w.
```

This is elementary and should be written rigorously.

### Lemma 2: Phase-Entry-Return Law

For a chosen lift $x=r_w+k2^n$,

```math
Q(w,x)
=
-\log_2
\left(
\frac{D_{n,u}|x^*_w-x|}{2^n\min(x,T_w(x))}
\right).
```

If $x$ and $T_w(x)$ are near each other, this gives

```math
Q(w,x)
=
\text{phase bits}+\text{entry bits}-\log_2 D_{n,u}+O(2^{-Q}).
```

This should formalize why phase and entry are dual in the data.

### Lemma 3: Prefix Visibility Bound

For a word $w$, the minimum start whose whole length-$n$ window stays above a
floor $L$ is

```math
V_L(w)
=
\max_j
\left\lceil
\frac{L2^j-\alpha_j(w)}{3^{s_j}}
\right\rceil.
```

This is already implemented as `visibility_lower_bound`.  It gives an exact
entry lower bound independent of the fixed point.  It may become a bridge
between low-entry supply and prefix-mass distribution.

### Lemma 4: AB-Local Danger Has Row-Scale Entry

For a theorem-capable AB-local danger class $\mathcal D_A(\epsilon,\eta)$,
prove or sharply conjecture:

```math
w\in\mathcal D_A(\epsilon,\eta)
\quad\Longrightarrow\quad
r_w \ge 2^{n-C(\epsilon,\eta)}
```

or the weaker return-compatible form:

```math
w\in\mathcal D_A(\epsilon,\eta),\quad
|\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
\quad\Longrightarrow\quad
r_w \ge 2^{n-C(\epsilon,\eta,Q)}.
```

This is the first nontrivial theorem candidate and the clearest reflection of
the current data.

## Counterpressure To Keep Visible

The row $(233,147)$ supplied outlier has:

| floor | entry bits | phase bits | $Q$ | Green loss | mass delay |
|---:|---:|---:|---:|---:|---:|
| `0.356` | `38.5` | `194.5` | `7.095` | `1.491` | `0.291` |

This means:

- low-entry supply can have substantially better Green/mass behavior than the
  median supplied frontier;
- a theorem cannot simply say supplied words have large Green loss or large
  mass delay;
- the target must be a high-row frontier ceiling, not a universal low-row
  monotonicity claim.

The high-row symbolic scan also matters:

| row | AB-local floor q90/top | AB-local entry q50/q90 |
|---|---:|---:|
| $(401,253)$ | `0.788/1.000` | `400.0/400.8` |
| $(970,612)$ | `0.796/0.999` | `969.0/969.9` |
| $(2593,1636)$ | `0.795/1.000` | `2592.0/2592.8` |

High-floor symbolic danger persists.  The theorem must be an integer-entry
exclusion, not a symbolic scarcity statement.

## Immediate Work Plan

1. **Write the exact low-entry and phase-entry lemmas.**
   These are algebraically straightforward and should become reliable
   foundation.
2. **Define AB-local danger as a formal class.**
   Start with thresholds in $F_A(w)$, Green loss, and mass delay, then try to
   replace thresholds with lower-envelope inequalities.
3. **Try to prove row-scale entry for the AB-local danger class.**
   This is the first serious theorem attempt.
4. **If that fails, weaken to a return-compatible version.**
   Prove that AB-local danger may exist at low entry only when
   $|\rho_w-D_{n,u}r_w|$ is too large for high $Q$.
5. **Only then return to probes.**
   The next probes should target the exact failed lemma, not scan more
   observables broadly.

## Current Best Guess

The most viable theorem route is:

```text
AB floor is controlled by cyclic lower-envelope mass.
Low-entry near-return imposes triangular $2$-adic constraints on the word.
Those constraints force enough delayed or misplaced reciprocal-prefix mass
that the AB-local lower-envelope floor cannot be maintained at large row.
```

The weakest link is the middle sentence.  We do not yet have a clean map from
the triangular residue constraint

```math
r_w<2^B,\qquad \rho_w\approx D_{n,u}r_w
```

to a lower-envelope or mass-displacement inequality.  That is the core of the
algebraic spike.

## First Exact Low-Entry Language Probe

Added `tools/probe_low_entry_language_certificate.py` as the first executable
version of the low-entry language direction.

The probe does not yet compress the language into an automaton.  Instead, it
enumerates the exact base-residue slice:

```math
1\le r<2^B,\qquad B<n.
```

For each start $r$, it computes the first $n$ accelerated parity bits.  If the
word has the target row $(n,u)$, then $r$ is the base parity-cylinder residue
$r_w$.  The probe then attaches:

- endpoint return quality $Q$ from the actual pair $(r,T_w(r))$;
- AB floor ratio $F_A(w)$;
- Green floor loss;
- mass-delay and mass-$L^1$ displacement;
- local-minimum count.

This gives a finite-language approximation to:

```text
low-entry 2-adic supply language
  -> Green/lower-envelope outputs
  -> AB floor frontier.
```

### Run 1: Small And Medium Exact Caps

Command:

```bash
uv run python tools/probe_low_entry_language_certificate.py \
  --row 34,21 --row 55,34 --row 89,56 \
  --cap-bits 16 --cap-bits 18 \
  --return-threshold 0 --return-threshold 1 --return-threshold 2 \
  --return-threshold 3 --return-threshold 5 --return-threshold 7 \
  --progress-every 200000 \
  --output-prefix working_data/low_entry_language_rows34_55_89_B16_18 \
  --plot working_data/ab_green_visuals/low_entry_language_rows34_55_89_B16_18.png
```

Outputs:

- `working_data/low_entry_language_rows34_55_89_B16_18_summary.csv`
- `working_data/low_entry_language_rows34_55_89_B16_18_records.csv`
- `working_data/ab_green_visuals/low_entry_language_rows34_55_89_B16_18.png`

![Exact low-entry language, rows 34/55/89](../../working_data/ab_green_visuals/low_entry_language_rows34_55_89_B16_18.png)

Key results:

| row | $B$ | matched | strongest $Q$ tail | floor ceiling in that tail |
|---:|---:|---:|---:|---:|
| $(34,21)$ | `18` | `13924` | no records with $Q\ge 1$ | - |
| $(55,34)$ | `18` | `5927` | only `2` records with $Q\ge 0$ | `0.182` |
| $(89,56)$ | `18` | `752` | `20` records with $Q\ge 3$ | `0.248` |

For row $(89,56)$ the full low-entry cap has top floor `0.505`, but imposing
$Q\ge 3$ drops the top floor to `0.248`.  That is the first clean
finite-language version of the desired implication.

### Run 2: Larger Exact Cap And Larger Row

Command:

```bash
uv run python tools/probe_low_entry_language_certificate.py \
  --row 89,56 --row 145,91 \
  --cap-bits 20 \
  --return-threshold 0 --return-threshold 1 --return-threshold 2 \
  --return-threshold 3 --return-threshold 5 --return-threshold 7 \
  --progress-every 500000 \
  --output-prefix working_data/low_entry_language_rows89_145_B20 \
  --plot working_data/ab_green_visuals/low_entry_language_rows89_145_B20.png
```

Outputs:

- `working_data/low_entry_language_rows89_145_B20_summary.csv`
- `working_data/low_entry_language_rows89_145_B20_records.csv`
- `working_data/ab_green_visuals/low_entry_language_rows89_145_B20.png`

![Exact low-entry language, rows 89/145](../../working_data/ab_green_visuals/low_entry_language_rows89_145_B20.png)

Key results:

| row | $B$ | matched | $Q\ge 3$ count | $Q\ge 3$ top floor | higher $Q$ tail |
|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `20` | `3065` | `20` | `0.248` | none at $Q\ge 5$ |
| $(145,91)$ | `20` | `191` | `0` | - | none at $Q\ge 1$ |

The row $(89,56)$ result is stable from $B=16$ through $B=20$: the
high-return tail is small and its floor ceiling remains far below the
unconditioned low-entry top floor.

The row $(145,91)$ cap is more severe relative to row length, but it is still
useful: under a million exact low-entry starts produce only `191` row matches,
and none reach $Q\ge 1$.

### Interpretation

This does not prove the large-row theorem, but it sharpens the target.  The
first falsifiable statement to push is now:

```text
Among exact low-entry words, increasing return quality selects a sublanguage
whose AB floor ceiling drops sharply.
```

The likely theorem mechanism is not just "low entry causes floor loss."  Row
$(89,56)$ has low-entry words with floor near `0.505`.  The stronger and more
accurate statement is:

```text
low entry + near return causes floor loss.
```

In algebraic terms, the active coupling is the simultaneous constraint:

```math
r_w<2^B,\qquad |\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w.
```

The next proof-facing move is to replace raw enumeration by a compressed
weighted automaton or branch-and-bound state over:

```text
(partial residue state, odd-count budget, return-error interval,
 Green/lower-envelope lower bound).
```

If such a state can certify that high floor forces return-error expansion,
then the finite-language signal becomes a theorem route.

### Automaton Feasibility Check

Existing triangular residue-bit state growth machinery was run on the same
larger caps:

```bash
uv run python tools/probe_triangular_residue_state_growth.py \
  --row 89,56 --cap-bits 16 --cap-bits 18 --cap-bits 20 \
  --layer-every 10 \
  --output working_data/triangular_state_growth_row89_56_B16_18_20.md

uv run python tools/probe_triangular_residue_state_growth.py \
  --row 145,91 --cap-bits 20 \
  --layer-every 15 \
  --output working_data/triangular_state_growth_row145_91_B20.md
```

Outputs:

- `working_data/triangular_state_growth_row89_56_B16_18_20.md`
- `working_data/triangular_state_growth_row145_91_B20.md`

Summary:

| row | $B$ | exact starts | accepted row words | peak states | transitions |
|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `16` | `65535` | `301` | `19275` | `440338` |
| $(89,56)$ | `18` | `262143` | `752` | `68835` | `1577297` |
| $(89,56)$ | `20` | `1048575` | `3065` | `246912` | `5731713` |
| $(145,91)$ | `20` | `1048575` | `191` | `246912` | `6293624` |

This is encouraging for the automaton program.  The uncompressed exact
enumeration is still fast at these caps, but the triangular DP already gives a
state language that is smaller than raw starts and has clear layer structure.

The next implementation target is to augment those states with intervals or
safe lower bounds for:

- return-error bits, i.e. the size of $\rho_w-D_{n,u}r_w$;
- Green/lower-envelope loss;
- an upper bound for attainable AB floor.

That would turn the current exact enumeration into an actual certificate
search.

## Reformulated Algebraic Program After Exact Low-Entry Runs

The first exact-language runs clarify an important correction:

```text
low entry alone is not the theorem.
low entry + near return is the theorem.
```

The row $(89,56)$ evidence is decisive for this distinction:

- at $B=20$, low-entry words reach floor `0.505`;
- at $B=22$, low-entry words reach floor `0.563`;
- but at both caps, the $Q\ge 3$ sublanguage has exactly `20` records and top
  floor `0.248`;
- no record reaches $Q\ge 5$.

So the algebraic object should be the return-filtered low-entry language:

```math
\mathcal L(n,u,B,Q)
=
\left\{
w:
\begin{array}{l}
|w|=n,\ \sum_i w_i=u,\\
0<r_w<2^B,\\
Q_w(r_w)\ge Q
\end{array}
\right\}.
```

Here

```math
Q_w(r_w)
=
\log_2\frac{\min(r_w,T_w(r_w))}{|T_w(r_w)-r_w|}
=
\log_2\min(r_w,T_w(r_w))
-\log_2\left|\frac{\rho_w-D_{n,u}r_w}{2^n}\right|.
```

In the near-return regime this is essentially:

```math
Q_w(r_w)
\approx
n+\log_2 r_w-\log_2|\rho_w-D_{n,u}r_w|.
```

Thus the active constraint is not merely $r_w<2^B$.  It is the simultaneous
small-cancellation condition:

```math
0<r_w<2^B,\qquad
|\rho_w-D_{n,u}r_w|\lesssim 2^{n-Q}r_w.
```

The revised theorem target is therefore:

```math
\sup_{w\in\mathcal L(n,u,B,Q)}F_A(w)
\le
\Theta(n,u,B,Q),
```

with $\Theta$ dropping as $Q$ increases and, ideally, remaining below the
cycle-relevant threshold for large rows.

### Why This Is Better Than The Previous Formulation

The previous candidate

```text
low entry -> AB floor loss
```

is false or too weakly stated: row $(89,56)$ has low-entry words with
moderate floor.  The observed suppression appears only when the return-error
equation is imposed.

The theorem-facing mechanism now becomes:

```text
high AB floor can coexist with low entry,
but high AB floor fixes the weighted mass geometry in a way that makes
\rho_w-D_{n,u}r_w too large for high return quality.
```

This places the Green kernel in the right role.  It is not a replacement for
the $2$-adic constraint.  It is the detector for the floor geometry that should
force return-error expansion inside the low-entry language.

### Harder Compression Check

The triangular state-growth probe was pushed to $B=22$ and $B=24$:

| row | $B$ | exact starts | accepted row words | peak states | transitions |
|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `22` | `4194303` | `14895` | `889180` | `20713413` |
| $(145,91)$ | `22` | `4194303` | `1130` | `889180` | `23258932` |
| $(233,147)$ | `22` | `4194303` | `4` | `889180` | `23685950` |
| $(233,147)$ | `24` | `16777215` | `62` | `3213595` | `87737948` |

Outputs:

- `working_data/triangular_state_growth_row89_56_B22.md`
- `working_data/triangular_state_growth_row145_91_B22.md`
- `working_data/triangular_state_growth_row233_147_B22.md`
- `working_data/triangular_state_growth_row233_147_B24.md`

This is strong evidence that compression is worth pushing.  The $B=24$ run
represents `16.7M` exact starts with `3.2M` peak states and completes on the
current machine without hitting a `5M` state cap.

The next compressed probe should not merely count accepted row words.  It
should augment each triangular state with a conservative summary of:

```text
return-error scale,
AB floor upper bound,
Green/lower-envelope lower bound.
```

That augmented state is the first realistic certificate engine.  Its target is
to prove that any path keeping AB floor high must end with return quality below
the required $Q$ threshold.

### Updated Exact Run

The scored exact run was also pushed to row $(89,56)$ at $B=22$:

```bash
uv run python tools/probe_low_entry_language_certificate.py \
  --row 89,56 \
  --cap-bits 22 \
  --return-threshold 0 --return-threshold 1 --return-threshold 2 \
  --return-threshold 3 --return-threshold 5 --return-threshold 7 \
  --progress-every 1000000 \
  --output-prefix working_data/low_entry_language_row89_56_B22 \
  --plot working_data/ab_green_visuals/low_entry_language_row89_56_B22.png
```

Outputs:

- `working_data/low_entry_language_row89_56_B22_summary.csv`
- `working_data/low_entry_language_row89_56_B22_records.csv`
- `working_data/ab_green_visuals/low_entry_language_row89_56_B22.png`

![Exact low-entry language, row 89 B22](../../working_data/ab_green_visuals/low_entry_language_row89_56_B22.png)

Summary:

| row | $B$ | matched | unconditioned top floor | $Q\ge 3$ count | $Q\ge 3$ top floor | higher $Q$ tail |
|---:|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `22` | `14895` | `0.563` | `20` | `0.248` | none at $Q\ge 5$ |

This is the clearest current empirical support for the revised theorem shape.

## Augmented Return-State Prototype

Added `tools/probe_augmented_return_state.py`.

Purpose: test whether triangular compression survives after adding enough
height information to bound return quality.  The existing triangular DP
compresses parity supply but discards exact height.  The augmented prototype
keeps conservative intervals for:

- start value $r$;
- current terminal value after the generated prefix;
- the usual triangular residue state and odd-count budget.

At the final layer this gives an upper bound for:

```math
Q_w(r_w)=\log_2\frac{\min(r_w,T_w(r_w))}{|T_w(r_w)-r_w|}.
```

The bound is conservative.  If the augmented automaton says no state can reach
$Q\ge q$, then no exact path in the represented low-entry language can reach
that threshold.  If it says a state can reach $Q\ge q$, the state may still be
a false positive because intervals lose correlation.

### Bucket-Width Experiment

Commands:

```bash
uv run python tools/probe_augmented_return_state.py \
  --row 89,56 --cap-bits 16 \
  --bucket-bits 8 --bucket-bits 10 --bucket-bits 12 \
  --threshold 1 --threshold 2 --threshold 3 --threshold 5 \
  --layer-every 89 \
  --output working_data/augmented_return_state_row89_56_B16_buckets8_10_12.md

uv run python tools/probe_augmented_return_state.py \
  --row 89,56 --cap-bits 18 \
  --bucket-bits 8 \
  --threshold 1 --threshold 2 --threshold 3 --threshold 5 \
  --layer-every 89 \
  --max-states 3000000 \
  --output working_data/augmented_return_state_row89_56_B18_bucket8.md

uv run python tools/probe_augmented_return_state.py \
  --row 89,56 --cap-bits 20 \
  --bucket-bits 8 \
  --threshold 1 --threshold 2 --threshold 3 --threshold 5 \
  --layer-every 89 \
  --max-states 3000000 \
  --output working_data/augmented_return_state_row89_56_B20_bucket8.md

uv run python tools/probe_augmented_return_state.py \
  --row 89,56 --cap-bits 22 \
  --bucket-bits 8 \
  --threshold 1 --threshold 2 --threshold 3 --threshold 5 \
  --layer-every 89 \
  --max-states 3000000 \
  --output working_data/augmented_return_state_row89_56_B22_bucket8.md
```

Outputs:

- `working_data/augmented_return_state_row89_56_B16_buckets8_10_12.md`
- `working_data/augmented_return_state_row89_56_B18_bucket8.md`
- `working_data/augmented_return_state_row89_56_B20_bucket8.md`
- `working_data/augmented_return_state_row89_56_B22_bucket8.md`

Summary for bucket width `2^8`:

| row | $B$ | accepted weight | peak states | possible $Q\ge 3$ weight | possible $Q\ge 5$ weight |
|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `16` | `301` | `19890` | `32` | `0` |
| $(89,56)$ | `18` | `752` | `71839` | `32` | `0` |
| $(89,56)$ | `20` | `3065` | `260908` | `32` | `0` |
| $(89,56)$ | `22` | `14895` | `952497` | `32` | `0` |

Exact comparison from `tools/probe_low_entry_language_certificate.py`:

| row | $B$ | exact $Q\ge 3$ count | exact $Q\ge 5$ count | augmented $Q\ge 3$ upper | augmented $Q\ge 5$ upper |
|---:|---:|---:|---:|---:|---:|
| $(89,56)$ | `16` | `20` | `0` | `32` | `0` |
| $(89,56)$ | `18` | `20` | `0` | `32` | `0` |
| $(89,56)$ | `20` | `20` | `0` | `32` | `0` |
| $(89,56)$ | `22` | `20` | `0` | `32` | `0` |

This is the first genuine certificate-shaped compression result.  It is not
yet a Green/floor theorem, but it shows that a modest height augmentation of
the triangular state language can prove a nontrivial high-return exclusion in
the finite cap model.

The next variation should attach a floor upper bound to these same states.
The target is:

```text
for states with possible Q >= 3,
prove an AB floor ceiling using Green/lower-envelope interval data.
```

This is narrower and more promising than trying to bound floor over all
low-entry states.

### Background High-Row Return Spike

Launched a sequential detached run for higher-row data:

- screen session: `step3_high_row_return_20260616`
- script: `working_data/run_step3_high_row_return_spike_20260616.zsh`
- log: `working_data/step3_high_row_return_20260616.log`
- status check: `screen -ls | rg step3_high_row_return_20260616`

The script runs:

1. exact low-entry language scoring for row $(233,147)$ at $B=24$;
2. augmented return-state compression for row $(233,147)$ at $B=24$ with
   bucket width `2^8` and a `8M` state cap.

Expected outputs:

- `working_data/low_entry_language_row233_147_B24_summary.csv`
- `working_data/low_entry_language_row233_147_B24_records.csv`
- `working_data/ab_green_visuals/low_entry_language_row233_147_B24.png`
- `working_data/augmented_return_state_row233_147_B24_bucket8.md`

Reason for this run: row $(233,147)$ is the smallest row in our current
high-return supplied outlier data, and $B=24$ has already been shown feasible
for the base triangular state counter.  This run tests whether the same
near-return floor suppression and compressed return-bound behavior persist at a
larger row.

Exact phase completed:

| row | $B$ | starts | matched | $Q\ge 7$ count | top floor | top $Q$ | top Green | top delay |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `24` | `16777215` | `62` | `62` | `0.186` | `7.104` | `2.425` | `0.392` |

This is a strong high-row confirmation of the revised target.  The cap
produces genuine high-return low-entry words, but their AB floor ceiling is
very low.

Augmented compression phase also completed:

| row | $B$ | bucket bits | accepted weight | peak states | final states | $Q\ge 7$ upper weight |
|---:|---:|---:|---:|---:|---:|---:|
| $(233,147)$ | `24` | `8` | `62` | `3494195` | `51` | `62` |

Output:

- `working_data/augmented_return_state_row233_147_B24_bucket8.md`

Interpretation: unlike row $(89,56)$, the return filter does not shrink the
final language here because every exact accepted low-entry word already has
$Q\ge 7$.  The compression still works: the final high-return language is
represented by `51` states carrying `62` exact starts.  Therefore the next
certificate layer for this row must be floor/Green, not return filtering.

This is a useful split in behavior:

- row $(89,56)$: return filtering is the main suppressor;
- row $(233,147)$: return filtering is already satisfied, and Green/floor loss
  is the main suppressor.

That suggests the proof should not rely on one suppressor acting uniformly at
all rows.  The robust statement is still:

```text
low-entry near-return language has low AB floor,
but the reason may be return scarcity in some rows and Green/floor loss in
others.
```

### Decision After First Certificate Prototype

The augmented return-state result is promising enough to push, but brute force
alone is no longer the best next move.

Recommended order:

1. **Let the current high-row augmented run finish.**
   It is already beyond the large peak-state layers for row $(233,147)$ at
   $B=24$ and has not hit the `8M` cap.  Its final $Q$-upper table will tell
   whether the return certificate scales from row $(89,56)$ to row $(233,147)$.
2. **Refine the certificate before pushing much higher.**
   The current augmented state stores start and terminal intervals separately,
   which loses correlation.  The cleaner next state should store a bucketed
   endpoint gap

   ```math
   G_j = y_j-r_j
   ```

   or directly the final return-error numerator

   ```math
   E_w=\rho_w-D_{n,u}r_w.
   ```

   This should tighten false positives and is closer to the algebraic object.
3. **Restrict floor/Green work to the high-return survivor states.**
   On row $(89,56)$ the compressed return certificate leaves only `32`
   possible $Q\ge 3$ starts for every cap from $B=16$ through $B=22$.  That is
   the right place to attach Green/lower-envelope data.  Trying to bound floor
   over all low-entry states is too broad and already known to be false.
4. **Do one algebraic turn now.**
   The empirical statement is sharp enough to formalize:

   ```math
   \mathcal L(n,u,B,Q)
   =
   \left\{
   w:
   0<r_w<2^B,\quad
   |\rho_w-D_{n,u}r_w|\le 2^{n-Q}r_w
   \right\}.
   ```

   The core proof question becomes:

   ```text
   Why do high floor / low Green words make E_w too large
   inside the low-entry 2-adic language?
   ```

The simplification is important: the first certificate theorem can ignore most
of the AB floor machinery and prove only a return-quality exclusion.  Then the
second theorem only has to bound floor on the tiny high-return survivor
language, not on the full low-entry language.

This gives a two-lemma route:

```text
Lemma A: low-entry automaton + return-error state leaves a tiny high-Q language.
Lemma B: every high-Q survivor has Green/lower-envelope floor loss.
```

## High-Row Survey Adjustment

The user correctly flagged that rows such as $(89,56)$ and $(233,147)$ may
still sit in a small-row structural regime.  They are valuable for algebraic
discovery, but the Step 3 target is much larger.  We therefore separated two
different notions of "high-row survey."

### Start-First Sampling Is Not The Right High-Row Approximation

A smoke probe sampled arbitrary starts $1\le x<2^B$ and ran a fixed accelerated
window:

- tool: `tools/probe_high_row_low_entry_survey.py`
- run: `n=256`, `B=20`, `200` sampled starts
- output:
  `working_data/high_row_low_entry_survey_smoke_summary.csv`
- plot:
  `working_data/ab_green_visuals/high_row_low_entry_survey_smoke.png`

This failed in a useful way.  The sampled windows concentrate in natural rows
far below neutrality.  Typical row gaps were tens of bits, and the best return
qualities were still negative; for example the largest row groups had
$\Delta=n-u\log_2 3$ between about `48` and `65` bits, with no $Q\ge 5$
samples.

Interpretation: arbitrary low-entry starts do not sample the Step 3
near-return cylinder.  They mostly measure generic Collatz drift, not the
dangerous row-conditioned language.  High-row probing must be row-first or
conditioned on near-return structure.

### Sparse Row-First Phase/Cylinder Scan

We then ran a sparse row-conditioned scan at positive-denominator rows close
to neutrality:

| row | $\Delta=n-u\log_2 3$ |
|---:|---:|
| $(1024,646)$ | `0.114` |
| $(2048,1292)$ | `0.228` |
| $(4096,2584)$ | `0.457` |
| $(8192,5168)$ | `0.914` |

The row-first scan scores AB, AB-local perturbations, and random fixed-row
controls using:

- AB floor ratio;
- Green floor loss;
- mass-delay proxy;
- best phase root;
- best entry root;
- best near-return root.

First sparse outputs:

- `working_data/high_row_phase_scan_rows1024_2048_4096_seed2026061602.csv`
- `working_data/high_row_phase_scan_rows1024_2048_4096_seed2026061602_summary.csv`
- `working_data/high_row_phase_scan_row8192_timing.csv`
- `working_data/high_row_phase_scan_row8192_timing_summary.csv`
- `working_data/ab_green_visuals/high_row_phase_scan_rows1024_2048_4096_seed2026061602.png`

![Sparse high-row phase scan](../../working_data/ab_green_visuals/high_row_phase_scan_rows1024_2048_4096_seed2026061602.png)

Initial read:

- AB itself keeps floor `1.0`, but its useful phase is weak and its entry
  coordinate remains near row scale.
- Random fixed-row words have very low AB floor; this becomes more severe by
  row `4096`.
- AB-local perturbations preserve moderate floor, but so far do not show a
  clean low-entry phase breakthrough.
- The scatter is structured, especially in the Green-loss/mass-delay panel,
  so this is not merely residual random noise.

This does not yet show large-row simplification.  It does show that the key
separation persists at rows much larger than the exact low-entry certificate
rows:

```text
symbolic AB floor lives near the AB point,
while row-conditioned phase/entry compatibility remains near row scale.
```

### Paused Detached High-Row Survey

A conservative detached survey was launched to extend the row-first scan:

- session: `step3_high_row_phase_survey_20260616`
- script:
  `working_data/run_step3_high_row_phase_survey_20260616.zsh`
- log:
  `working_data/step3_high_row_phase_survey_20260616.log`
- rows: $(4096,2584)$, $(8192,5168)$, $(16384,10337)$
- samples per row: AB plus `80` samples at each swap depth `8`, `32`, `128`,
  plus `80` random fixed-row controls
- progress: every `40` scored words
- expected outputs:
  `working_data/high_row_phase_scan_rows4096_8192_16384_seed2026061604.csv`,
  `working_data/high_row_phase_scan_rows4096_8192_16384_seed2026061604_summary.csv`,
  and
  `working_data/ab_green_visuals/high_row_phase_scan_rows4096_8192_16384_seed2026061604.png`

Status check:

```bash
screen -ls
tail -f working_data/step3_high_row_phase_survey_20260616.log
```

This run was intentionally stopped when the project shifted back to algebra.
The log is useful partial evidence only: it reached row $(4096,2584)$ at
`320/321` generated words and found `best_phase=8.875`, but the scanner writes
CSV outputs only after the full multi-row run, so no completed summary should
be inferred from this interrupted job.

## Algebraic Turn: Cylinder Closure Cocycle

The high-row scans sharpened the algebraic target.  The obstruction is not
that AB-like words have large fixed coordinates.  In near-neutral rows the AB
cyclic fixed-coordinate floor is only moderate-scale.  The row-scale
obstruction is instead a cylinder congruence obstruction:

```text
AB-like words can have good cyclic fixed-coordinate floor,
but their fixed coordinates do not align with low-entry parity-cylinder
residues.
```

This suggests a cleaner algebraic object.

Fix a row $(n,u)$ with $D=2^n-3^u>0$, and write

```math
M=2^n,\qquad H=2^{n-1}.
```

For a bit $b\in\{0,1\}$ define the one-step affine branch

```math
C_b(t)=\frac{(1+2b)t+b}{2},
\qquad
a_b=\frac{1+2b}{2}.
```

Let $X_j(w)$ be the cyclic fixed coordinate at root $j$:

```math
X_j(w)=\frac{\rho_j(w)}{D},
```

where $\rho_j(w)$ is the cyclic numerator of the word rooted at $j$.  The
existing affine cocycle machinery already gives the exact recurrence

```math
X_{j+1}=C_{w_j}(X_j).
```

Let $R_j(w)$ be the least nonnegative parity-cylinder residue for the same
cyclic root.  After one accelerated step, the next cyclic residue is determined
only modulo $2^{n-1}$:

```math
R_{j+1}\equiv C_{w_j}(R_j)\pmod H.
```

The missing top bit is the new source term.  Define $\kappa_j(w)\in\mathbb Z$
by

```math
R_{j+1}=C_{w_j}(R_j)+\kappa_j H.
```

Range check:

```math
\kappa_j\in\{0,1\}\quad\text{if }w_j=0,
```

and

```math
\kappa_j\in\{-2,-1,0,1\}\quad\text{if }w_j=1.
```

Now define the normalized fixed/residue gap

```math
g_j(w)=\frac{R_j(w)-X_j(w)}{H}.
```

Subtracting the two affine recurrences gives the exact closure cocycle

```math
g_{j+1}=a_{w_j}g_j+\kappa_j.
```

After one full cycle, $\prod_j a_{w_j}=3^u/2^n$.  Hence the cyclic solution is

```math
g_j
=
\frac{1}{1-3^u/2^n}
\sum_{t=0}^{n-1}
\kappa_{j+t}
\prod_{m=t+1}^{n-1}a_{w_{j+m}},
```

with indices read cyclically.

This is the most useful algebraic reformulation so far.  It turns cylinder
phase into a weighted finite-alphabet source sum.  Because the project phase
metric is normalized by $M=2^n$ while $g_j$ is normalized by $H=2^{n-1}$, the
phase observable is exactly

```math
\operatorname{dist}\left(\frac{g_j}{2},\mathbb Z\right),
```

and low-entry near-return requires a root for which $g_j$ is extremely close
to zero.

### Low-Entry Near-Return In The New Coordinates

At a low-entry root, $R_j<2^B$.  Since

```math
T_w(R_j)-R_j
=
\left(1-\frac{3^u}{2^n}\right)(X_j-R_j),
```

the condition $Q_w(R_j)\ge Q$ implies approximately

```math
|X_j-R_j|
\lesssim
\frac{2^{-Q}R_j}{1-3^u/2^n}.
```

Therefore

```math
|g_j|
\lesssim
\frac{2^{B-n+1-Q}}{1-3^u/2^n}.
```

For the intended large-row regime, this is an exponentially small target
unless $B$ is already row-scale.  Thus Step 3 can be restated as:

```text
show that high AB floor / low Green words cannot make the closure-cocycle
coordinate g_j exponentially small at a low-entry root.
```

This matches the high-row scans: AB-local danger has respectable floor and
low Green cost, but its best phase bits remain small relative to the
`n-B` precision that low-entry near-return would require.

### Where AB Floor Enters

The AB floor is a statement about the fixed-coordinate cocycle:

```math
F_A(w)
=
\frac{\min_j X_j(w)}{\min_j X_j(A_{n,u})},
```

up to the existing same-row proportional normalization used by
`minimum_reciprocal_prefix_weight`.

So the algebra now cleanly separates the two layers:

```text
AB / Green layer:       controls the real fixed-coordinate orbit X_j.
integer supply layer:   controls the top-bit source kappa_j and the gap orbit g_j.
```

The hard bridge is no longer hidden.  We need to prove that an AB-like
fixed-coordinate orbit cannot have a top-bit source $\kappa$ whose weighted
closure sum nearly cancels at a low-entry root.

### Theorem-Facing Hypothesis

Let $\mathcal D_A(\epsilon,\eta)$ be an AB-danger class, for example words
with

```math
F_A(w)\ge 1-\epsilon
```

and Green/mass defect at most $\eta$.  The theorem-shaped hypothesis is:

```math
w\in\mathcal D_A(\epsilon,\eta),\quad R_j(w)<2^B
\quad\Longrightarrow\quad
|K_j(w)|
\ge
2^{-\Gamma(n,\epsilon,\eta,B)},
```

where

```math
K_j(w)=\left(1-\frac{3^u}{2^n}\right)g_j(w).
```

The shift from $\operatorname{dist}(g_j/2,\mathbb Z)$ to $K_j$ is important.
Phase detects closeness to some lift of the residue cylinder.  Low-entry
near-return at the base residue requires the stronger condition that the
selected low-entry root has $g_j$ close to `0`, not merely close to an even
integer.  The normalized variable $K_j$ removes the large resolvent factor and
is directly proportional to the return error at the base lift.

The desired bound has $\Gamma(n,\epsilon,\eta,B)$ growing much slower than
$n-B$ in the cycle-relevant regime, ideally $O(\log n)$ or
$O_{\epsilon,\eta}(1)$ after the entry dependence is isolated.

Combined with the low-entry near-return inequality above, this would exclude
AB-danger words from the integer supply cylinder whenever

```math
\Gamma(n,\epsilon,\eta)
<
n-B+Q+\log_2(1-3^u/2^n)-O(1).
```

That is the cleanest current route to a theorem: prove a base-lift
closure-error lower bound for the finite source cocycle inside the AB/Green
danger class.

### Why This Is Promising

This formulation has several advantages:

- it uses exact algebra rather than a fitted observable;
- $\kappa_j$ has a finite alphabet with small range;
- the gap recurrence is linear once $\kappa$ is known;
- low-entry near-return becomes a precise small-denominator cancellation
  event;
- Green remains useful, but only as a way to restrict the allowed source
  sequences rather than as the metric itself.

The main risk is also clear: $\kappa$ is a top-bit/carry sequence.  It may be
arithmetically opaque relative to the smoother Green geometry of $X_j$.  If
the $\kappa$ source can pseudo-randomly cancel inside high-floor words, this
route may become a difficult counting theorem rather than a clean deterministic
barrier.

### Immediate Algebra Tasks

1. Prove the residue transition

   ```math
   R_{j+1}\equiv C_{w_j}(R_j)\pmod {2^{n-1}}
   ```

   with the project indexing conventions.
2. Prove the exact $\kappa$-cocycle formula for $g_j$.
3. Express the existing phase metric exactly as
   $\operatorname{dist}(g_j/2,\mathbb Z)$.
4. Define $\mathcal D_A(\epsilon,\eta)$ in fixed-coordinate/Green terms.
5. Try the first deterministic barrier:

   ```text
   high fixed-coordinate floor + low Green defect
   -> no exponentially small base-lift closure error.
   ```

This is now the preferred algebraic spike target.

### Four-Reviewer Synthesis

Four agnostic reviews converged on the same high-level assessment:

```text
the closure-cocycle formulation is the right front door,
but it must be stated as a base-lift alignment theorem, not as a generic
phase theorem.
```

The strongest simplification is a two-layer model:

```text
real layer:      fixed-coordinate orbit X_j(w);
integer layer:   cylinder-residue orbit R_j(w);
obstruction:     AB-like lower-envelope structure should prevent
                 exponentially accurate low-entry alignment X_j ~= R_j.
```

Recommended terminology:

- $X_j(w)$: fixed-coordinate orbit;
- $R_j(w)$: cylinder-residue orbit;
- $g_j(w)$: closure gap or alignment gap;
- $K_j(w)$: normalized closure error;
- $\operatorname{Floor}_{\text{AB}}(w)$: relative lower-envelope floor;
- $\mathcal L(n,u,B,Q)$: low-entry near-return language, preferably as rooted
  pairs $(w,j)$.

Main risks flagged by the reviews:

1. **Cycle connection.**  The low-entry base-residue theorem does not by itself
   exclude cycles with large lifts $x=R_j+k2^n$.  A separate cycle-relevant
   low-base-lift lemma or a large-lift extension is required.
2. **Carry cancellation.**  A finite $\kappa$ alphabet does not automatically
   prevent exponentially accurate cancellation.  Counting, entropy, or
   transversality may be needed if deterministic barriers fail.
3. **AB-danger definition.**  A theorem over an AB-like class is useful only if
   the class covers all cycle-dangerous high-floor words, including nonlocal
   or high-Green possibilities.
4. **Root quantifiers.**  Floor, Green wells, phase, entry, and return must be
   aligned at explicit roots.  Future theorem statements should use rooted
   words where possible.

The next non-empirical step is to write the exact foundational lemmas in the
new normalization:

```text
low-entry slice;
fixed-coordinate recurrence;
residue recurrence modulo 2^{n-1};
kappa range and closure-gap recurrence;
K_j / return-error identity;
rooted low-entry near-return language.
```

After those are formalized, the first small probes should not be broad scans.
They should test possible failure modes of the exact theorem target:

- root-selection artifact checks;
- matched $\kappa$ null models;
- local H2/H4 response of $K_j$;
- adversarial searches for high-floor low-Green words with tiny base-lift
  closure error.

## Foundational Lemma Sequence

This is the next algebraic work package.  It replaces informal phase/entry
language with rooted objects and exact identities.

### Setup

Fix a positive-denominator row $(n,u)$:

```math
M=2^n,\qquad D=2^n-3^u,\qquad H=2^{n-1}.
```

Let $w\in\{0,1\}^n$ with $\sum_i w_i=u$.  For a root $j$, write $w^{(j)}$ for
the cyclic rotation beginning at $j$.  Define:

```math
T_j(x)=\frac{3^u x+\rho_j}{M},
\qquad
X_j=\frac{\rho_j}{D},
```

where $\rho_j=\rho(w^{(j)})$ is the cyclic numerator.  Let $R_j$ be the least
nonnegative residue modulo $M$ whose positive lifts realize the rooted word
$w^{(j)}$.

The theorem should use rooted pairs $(w,j)$, not unrooted words, because the
low-entry condition, return equation, active lower-envelope wells, and phase
coordinates can occur at different roots.

### Lemma 1: Low-Entry Base Slice

If $0<x<2^B$, $B<n$, and $x$ realizes the rooted word $w^{(j)}$, then

```math
x=R_j.
```

Proof sketch: all starts realizing $w^{(j)}$ are congruent to $R_j$ modulo
$M=2^n$.  If $0<x<M$, only the least positive representative can occur.

Consequence: the low-entry language should be rooted:

```math
\mathcal L_*(n,u,B,Q)
=
\left\{
(w,j):
\begin{array}{l}
|w|=n,\ \sum_iw_i=u,\\
0<R_j<2^B,\\
Q_j(R_j)\ge Q
\end{array}
\right\}.
```

This lemma is elementary, but it is also a boundary of the current program.
It applies to low base residues.  A later cycle-exclusion argument must either
show that a cycle-relevant root enters this regime or extend the theory to
large lifts $R_j+kM$.

### Lemma 2: Fixed-Coordinate Recurrence

For $b\in\{0,1\}$ define

```math
C_b(t)=\frac{(1+2b)t+b}{2},
\qquad
a_b=\frac{1+2b}{2}.
```

Then the rooted fixed-coordinate orbit satisfies

```math
X_{j+1}=C_{w_j}(X_j).
```

Proof sketch: $X_j$ is the fixed point of $T_j$.  Applying the first branch
of the rooted word maps a fixed point for $w^{(j)}$ to the fixed point for
$w^{(j+1)}$.

Equivalent numerator recurrence:

```math
\rho_{j+1}
=
\frac{(1+2w_j)\rho_j+w_jD}{2}.
```

This is already implemented in `collatz.ab_green.recurrence_rho_vector`.

### Lemma 3: Cylinder-Residue Transition

The rooted residue orbit follows the same branch recurrence only after losing
one modulus bit:

```math
R_{j+1}\equiv C_{w_j}(R_j)\pmod H.
```

Proof sketch: if $x=R_j+\ell M$ realizes $w^{(j)}$, then one accelerated step
gives

```math
C_{w_j}(x)
=
C_{w_j}(R_j)+a_{w_j}\ell M.
```

Since $a_0M=H$ and $a_1M=3H$, the shifted value is congruent to
$C_{w_j}(R_j)$ modulo $H$.  The next $n-1$ parity symbols are the first
$n-1$ symbols of $w^{(j+1)}$, so this agrees with $R_{j+1}$ modulo $H$.

### Lemma 4: Carry Source And Range

Define the integer carry/source term $\kappa_j$ by

```math
R_{j+1}=C_{w_j}(R_j)+\kappa_jH.
```

Then:

```math
\kappa_j\in\{0,1\}
\quad\text{if } w_j=0,
```

and

```math
\kappa_j\in\{-2,-1,0,1\}
\quad\text{if } w_j=1.
```

Proof sketch: $0\le R_{j+1}<M$.  If $w_j=0$, then
$0\le C_0(R_j)<H$.  If $w_j=1$, then $0<C_1(R_j)<3H$.  The displayed ranges
are the possible integer shifts that return the value to the interval
$[0,M)$.

The alphabet is small, but not arbitrary.  A later task is to characterize
which $\kappa$ sequences can arise from cyclic words and least residues.

### Lemma 5: Closure-Gap Cocycle

Define the normalized closure gap

```math
g_j=\frac{R_j-X_j}{H}.
```

Then:

```math
g_{j+1}=a_{w_j}g_j+\kappa_j.
```

Proof: subtract Lemma 2 from Lemma 4 and divide by $H$.

The cyclic solution is:

```math
g_j
=
\frac{1}{1-3^u/M}
\sum_{t=0}^{n-1}
\kappa_{j+t}
\prod_{m=t+1}^{n-1}a_{w_{j+m}},
```

with cyclic indices.  This expresses closure alignment as a weighted finite
source sum.

### Lemma 6: Normalized Closure Error

Define

```math
K_j=
\left(1-\frac{3^u}{M}\right)g_j
=
\frac{D}{M}\frac{R_j-X_j}{H}.
```

Let

```math
E_j=\rho_j-DR_j.
```

Then the exact identities are:

```math
K_j=-\frac{E_j}{MH}=-\frac{2E_j}{M^2},
```

and

```math
T_j(R_j)-R_j
=
\frac{E_j}{M}
=
-HK_j.
```

Proof: use $X_j=\rho_j/D$ and $H=M/2$.

This is the theorem variable.  It is stronger and more relevant than phase:
$K_j$ measures base-lift return error, while phase only measures closeness to
some lift of the cylinder.

### Lemma 7: Exact Low-Entry Near-Return Inequality

Define the rooted return quality at the base residue by

```math
Q_j(R_j)
=
\log_2
\frac{\min(R_j,T_j(R_j))}{|T_j(R_j)-R_j|}.
```

Then $Q_j(R_j)\ge Q$ is exactly equivalent to

```math
|K_j|
\le
\frac{2^{-Q}}{H}\min(R_j,T_j(R_j)).
```

If additionally $0<R_j<2^B$, then

```math
|K_j|<2^{B-n+1-Q}.
```

This is the precise low-entry target.  Therefore any theorem proving

```math
(w,j)\in\mathcal D_A(\epsilon,\eta),\quad 0<R_j<2^B
\quad\Longrightarrow\quad
|K_j|\ge 2^{-\Gamma(n,\epsilon,\eta,B)}
```

excludes AB-danger words from $\mathcal L_*(n,u,B,Q)$ whenever

```math
\Gamma(n,\epsilon,\eta,B)<n-B-1+Q.
```

Constants in earlier phase/entry heuristics are now absorbed into the exact
$K_j$ identity.

### Lemma 8: Phase Is A Diagnostic Projection

The existing phase observable satisfies

```math
\phi_j
=
\operatorname{dist}
\left(
\frac{X_j-R_j}{M},
\mathbb Z
\right)
=
\operatorname{dist}
\left(
\frac{g_j}{2},
\mathbb Z
\right).
```

Thus phase bits detect whether $X_j$ is near any lift $R_j+kM$.  They do not
by themselves certify low-entry base-lift return.  For the proof program,
phase remains useful as a diagnostic projection of the closure gap, while
$K_j$ is the return-error variable.

### First Nontrivial Lemma Target

The first theorem attempt should be restricted, not universal:

```text
For AB plus bounded H2/H4 perturbations, prove that any root with
0<R_j<2^B has |K_j| bounded below by more than the low-entry
near-return threshold.
```

This avoids prematurely quantifying over every high-floor word.  If the
restricted lemma fails, the failure should produce an explicit adversarial
family and clarify whether the full route needs a counting theorem rather than
a deterministic barrier.

That split is more tractable than a single monolithic theorem.
