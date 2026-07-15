

# IAP-Bridge — Cycle Import and Coverage Work

Date: 2026-07-08  
Status: working snapshot / scope correction

## Purpose

This note records the current state of the bridge problem in the Integer
Admissibility Program (IAP).  The recent layered work should no longer be read
as a near-proof of Collatz.  It is better understood as a set of proved and
conditional obstruction mechanisms, together with a large open bridge problem:

```math
\text{hypothetical integer cycle}
\longrightarrow
\text{an addressable obstruction channel.}
```

The existing Layer 0, Layer 1, and Layer 2 results remain useful, but their
scope must be kept separate.

## Current state of affairs

### What is solid

Layer 0 gives genuine cycle-facing row restrictions.  A hypothetical nontrivial
integer cycle must lie in the surviving near-critical row regime after the
known exclusion bounds.

The AB/mechanical word for a row is a meaningful extremal comparison object.  It
is the best floor-profile candidate in the row.  AB minimax proves that every
non-AB necklace has a strictly smaller floor; it does not yet give a uniform
rate of loss in terms of distance from AB.

Layer 1 contains useful geometry of the mechanical AB necklace: its rotations,
local Sturmian factors and cylinders, determinant addresses, and selected
parent-anchor row families.  Rotations are roots of the same cyclic necklace,
cylinders classify its local factors, and positive-defect probes usually build
mechanical words in different rows.  Thus established Layer 1 does not yet
define a corridor of distinct parity arrangements inside one fixed row.

Layer 2 gives a strong conditional obstruction inside a selected parent-anchor
channel derived from the mechanical word.  It has not been proved for bounded
perturbations of that word and is not a global cycle exclusion.

### Main correction

The weak point in the last layered proof attempt was the Layer 1 handoff.  We
had:

```math
\text{cycle}
\Rightarrow
\text{survivor row}
\Rightarrow
\text{near-critical row window},
```

but not:

```math
\text{cycle}
\Rightarrow
\text{mechanical support-gap / parent-anchor corridor}
\Rightarrow
Q\in H_p.
```

The current Layer 2 interval

```math
H_p=[\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb Z)
```

is a parent-anchor admissibility object.  We have not proved that every
hypothetical cycle produces a witness in this exact object, or even in a finite
atlas of such parent-anchor objects.

### Conceptual picture

The intended global heuristic is still coherent:

```math
\text{arbitrary cycle word}
\Rightarrow
\begin{cases}
\text{outside the mechanical corridor}
  &\Rightarrow \text{floor loss or immediate inadmissibility},\\
\text{inside the mechanical corridor}
  &\Rightarrow \text{parent-anchor / atlas obstruction}.
\end{cases}
```


What is missing is the theorem version of this dichotomy.

A sharper set-theoretic version is useful.  For a Layer-0 survivor row `(n,u)`,
let

```math
\mathcal W(n,u)=\{w\in\{0,1\}^n: |w|_1=u\}
```

be the cyclic word-arrangement space.  Let `\mathcal P(n,u)` denote a proposed
future class of arbitrary words covered by a proved obstruction atlas, and let
`\mathcal B(n,u)` denote the words whose floor profile does not fall below the
verified exclusion threshold.  Current Layer 2 supplies only an AB-derived
channel from which some members of `\mathcal P` might eventually be built; it
does not define `\mathcal P` on arbitrary words.  The desired bridge theorem is

```math
(\mathcal W(n,u)\setminus \mathcal P(n,u))\cap \mathcal B(n,u)=\varnothing,
```

or equivalently

```math
\mathcal B(n,u)\subseteq \mathcal P(n,u).
```

In words: any row word that avoids rapid floor-loss must lie in the structured
mechanical / parent-anchor corridor that downstream obstruction can attack.  More
realistically, `\mathcal P` may need to be replaced by a finite or
low-complexity atlas:

```math
\mathcal B(n,u)\subseteq \bigcup_i \mathcal P_i(n,u),
```

with each `\mathcal P_i` carrying an `H_p`-like obstruction.  The obstruction
picture is severe: a hypothetical cycle would need to remain close enough to the
mechanical corridor to avoid floor loss, but avoid the particular parent-anchor
cells already obstructed by Layer 2.

## Reframed layers

### IAP-L0 — Survivor rows

Cycle-facing row/excess restrictions.  This is the cleanest global layer.

### IAP-L1A — Mechanical support-gap row geometry

Theory of the row's mechanical AB necklace: rooted rotations, support gaps,
Sturmian local factors, determinant/cylinder addresses, and selected
parent-anchor row families.  This is a rich analysis of one extremal cyclic
arrangement per row, not a proved high-floor corridor of distinct arrangements.

### IAP-L1B — General word import / AB stability

The true bridge layer.  For an arbitrary cyclic binary word `w` with row
`(n,u)`, compare `w` to the AB/mechanical word `A(n,u)` and prove a dichotomy:

```math
m_A-m(w)\ge \Phi(\operatorname{Def}_{AB}(w)).
```

The goal is to show that a word outside the mechanical support-gap corridor
loses enough floor, or violates enough immediate integer-cycle constraints, to
be excluded; surviving words should be forced into a controlled near-mechanical
class.

### IAP-L2 — Parent-anchor obstruction

Conditional obstruction inside the selected AB-derived parent-anchor channel.
Extension to near-AB words is a research target, not an established scope.

### IAP-Atlas — Coverage of near-AB survivor classes

Classify the near-AB survivor region into finitely many addressable obstruction
channels, possibly including but not limited to the current `H_p` objects.

## Important distinctions

### Mechanical support-gap corridor versus arbitrary cycle word

The mechanical support-gap corridor is not automatically the parity structure of
a hypothetical cycle.  It is the extremal, best-balanced support structure for
the row, together with its rotations, cylinders, and parent addresses.  A real
cycle word is an arbitrary cyclic binary word with `u` ones and `n-u` zeros,
subject to additional integer divisibility and trajectory constraints.

### Old L1B versus current parent-anchor bridge

Old L1B work mainly studied:

```math
m(w),\quad m_A,\quad G_A^-(w),\quad \text{lower fence},\quad \text{stable cell}.
```

The current Layer 2 obstruction needs more specific data:

```math
Qn-Pu=1,
\qquad
2212121,
\qquad
p=P+2,
\qquad
t=2,
\qquad
Q\in H_p.
```

These are adjacent but not the same bridge.  A key research question is whether
AB-stability or near-AB structure forces parent-anchor addressability, or
whether a broader atlas is needed.

### Current L1–L2 result

The current pathway should be stated as obstructing selected mechanical
parent-anchor data.  Rotations, determinant-parent structure, and
positive-defect row families enrich the analysis of that AB-derived channel,
but they do not establish exclusion of a class of nonmechanical words in one
fixed row.

## Existing useful work

The older L1B material remains relevant as bridge work.  It already provides a
branch-reduction scaffold:

```text
large integer cycle candidate
  -> low-floor branch
  -> large centered-defect branch
  -> stable centered branch
       -> upper-gate / HSE / L5-main type subcases
```

Useful partial directions include:

- low-floor branch closure below verified thresholds;
- lower-fence survival estimates;
- mismatch-credit lemmas;
- low-entry damage-spike targets;
- high-suffix escape / absorber / ridge classifications;
- asymptotic collapse of residual HSE cases.

These do not yet imply the determinant-parent or `H_p` assumptions needed by
current Layer 2, but they are likely the best source of bridge mechanisms.

## Main research directions

### 1. Outside-corridor floor-loss / inadmissibility theorem

Define quantitative defect coordinates for a general row word relative to the
mechanical support-gap corridor.  Possible measures:

- displacement of one-supports:

```math
e_j=a_j-\left\lfloor \frac{jn}{u}\right\rfloor;
```

- cyclic earthmover distance between support sets;
- exchange distance from the mechanical word;
- zero runs of length at least two;
- one runs of length at least three;
- imbalance of `A=10` and `B=110` blocks;
- local run-defect / H2-defect counts.

Target theorem:

```math
\operatorname{Def}_{AB}(w)\text{ large}
\Rightarrow
m(w)<2^{71}
```

or, more generally,

```math
m_A-m(w)\ge \Phi(\operatorname{Def}_{AB}(w)).
```

This would exclude words outside the mechanical corridor by verified-basin
bounds or by more immediate integer-cycle inadmissibility.

### 2. Near-mechanical survivor class

Define the class of words that survive the outside-corridor loss theorem:

```math
\mathcal N_{AB}(n,u)
=
\{w: m(w)\text{ remains above the verified threshold}\}.
```

Then characterize this class combinatorially and arithmetically.  The goal is a
low-complexity survivor region around the mechanical support-gap corridor, not a
single AB word.

### 3. Parent-anchor atlas

Test and prove whether near-mechanical survivor words admit determinant-parent
or parent-anchor addresses.  The desired covering form is:

```math
\mathcal N_{AB}(n,u)
\subseteq
\bigcup_i \mathcal H_i,
```

where each `\mathcal H_i` is an `H_p`-like obstruction channel.

The current Layer 2 work analyzes one AB-derived channel.  The bridge problem is
to determine whether any neighborhood of nonmechanical words inherits it and
whether additional channels can cover the remaining near-AB words.

### 4. `H_p` necessity audit

For the current parent-anchor interval

```math
H_p=[\alpha_p,\beta_p]\cap(r_Q+\Pi_p\mathbb Z),
```

audit each defining condition:

| Component | Question |
|---|---|
| residue `r_Q mod Pi_p` | Is it forced by integrality of an actual transported cycle coordinate? |
| upper endpoint `beta_p` | Is the cap bound forced by cycle minimum/active phase selection? |
| lower endpoint `alpha_p` | Are the lower-profile constraints necessary for cycle witnesses? |
| parent `P/Q` | Is the determinant parent forced, selectable, or only a modeled address? |
| active anchors `p,t,b` | Are these canonical, one cell of an atlas, or branch assumptions? |

This audit decides whether current `H_p` is a necessary cycle object or only a
sufficient comparison candidate.

### 5. Integer-compatible word filtering

Do not study all binary words only.  Add known integer-cycle constraints:

- divisibility of cyclic residues;
- congruence conditions for block maps;
- local minimum block constraints;
- shadow identity constraints;
- reciprocal / Hercher-type bounds;
- lift-zero or low-entry restrictions where applicable.

The key question is whether integer-compatible words are much closer to AB than
generic row words.

### 6. L1B branch ledger

Recast old L1B as a status ledger rather than a proof layer.  For each branch,
record:

| Branch | Known input | Existing obstruction | Missing proof |
|---|---|---|---|
| low-floor small rows | `m(w)<f m_A`, small `m_A` | verified-basin exclusion | threshold audit |
| low-floor large rows | `m(w)<f m_A`, large `m_A` | open | new floor/return bound |
| large defect | `G_A^-(w)>C/n` | damage heuristic | quantitative defect theorem |
| stable centered | lower fence holds | routes to L5/L2-style obstruction | import into correct cell |
| HSE / ridge | high-suffix escape | absorber/ridge machinery | residual terminal-shield closure |

This ledger should define exactly which cycle classes are already excluded,
which are conditionally routed, and which remain open.

### 7. Perturbative Layer 2

Current Layer 2 is tied to a sharp parent-anchor channel inside the mechanical
corridor.  A more robust version would ask whether the reflected-minimizer /
two-arc kernel obstruction survives across a larger parent-anchor atlas or under
bounded perturbations of the mechanical support-gap word.

Target form:

```math
w\in \mathcal N_{AB}(n,u)
\Rightarrow
\text{some generalized parent-anchor obstruction applies.}
```

This may require replacing a single `H_p` by a family of nearby intervals or a
word-dependent admissibility object.

## Near-term priorities

1. Stop presenting the layered work as a Collatz proof draft.
2. Preserve Layer 0, mechanical support-gap Layer 1, and conditional Layer 2 as
   valid components with explicit scope.
3. Build the L1B branch ledger.
4. Define two or three precise outside-corridor defect metrics and run small-row
   enumeration against `m_A-m(w)`.
5. Audit whether current `H_p` is necessary for any clearly defined class of
   cycle candidates.
6. Explore whether near-mechanical survivor words form a finite or
   low-complexity parent-anchor atlas.

## Working thesis

The plausible IAP route is not:

```math
\text{cycle}\Rightarrow\text{one exact AB/mechanical word}.
```

It is:

```math
\text{cycle word}
\Rightarrow
\begin{cases}
\text{outside the mechanical corridor}
  &\Rightarrow \text{floor loss or immediate inadmissibility},\\
\text{inside the mechanical corridor}
  &\Rightarrow \text{addressable obstruction atlas}.
\end{cases}
```

Equivalently, after Layer 0 fixes the row density, the remaining problem is to
show that no arrangement of the fixed number of `1`s can survive.  Arrangements
outside the mechanical support-gap corridor should lose floor or fail immediate
integer-admissibility tests; arrangements inside the corridor should be
obstructed by Layer 2 or by an atlas of Layer-2-like mechanisms.

The current work supplies one candidate obstruction channel for the second
branch but does not yet prove that any nonmechanical word enters it.


## Bridge ledger

### Entry 1 — Algebraic routes to outside-corridor loss

**Question.**  How can one prove algebraically that a word outside the
mechanical support-gap ordering loses floor quickly, or otherwise becomes
integer-inadmissible?

The desired theorem is a stability statement for the mechanical corridor.  It
should strengthen the AB minimax principle from a qualitative extremal result to
a quantitative loss bound:

```math
m_A-m(w)
\ge
\Phi(\operatorname{Def}_{\mathrm{mech}}(w)).
```

The primary theorem-facing defect should be the established centered
AB-envelope defect

```math
G_A^-(w)
=
\frac1{m_A}
\max_t
\left(
  (X_A(t)-m_A)-(X_w(t)-m(w))
\right)_+.
```

The scaled quantity $nG_A^-(w)$ is the existing stability coordinate.  The
older `weighted_loss_bits` statistic, built from exponentially weighted
reciprocal-prefix contributions, should be retained as a secondary diagnostic.
Combinatorial distances such as cyclic discrepancy, exchange distance, and run
defect are possible explanatory variables; they are not substitutes for
$G_A^-(w)$.  Every comparison must minimize over cyclic alignment with the AB
necklace.  Outside a narrow near-mechanical survivor class, the bound should
force

```math
m(w)<2^{71}
```

or an equivalent verified-basin threshold.

**Route A — Balancing / adjacent-swap ascent.**  View a non-mechanical word as
having a too-dense region of `1`s and a too-sparse region.  Define balancing
moves that move a `1` from an over-dense interval toward an under-dense interval,
terminating at the mechanical support-gap word.  Prove each move does not lower
and typically raises the minimum profile:

```math
m(Tw)\ge m(w)+\Delta(w).
```

Summing along a repair path would give

```math
m_A-m(w)\ge \sum_k \Delta(w_k).
```

This route is close in spirit to AB minimax, but the difficult part is obtaining
a uniform quantitative lower bound on the gain.

**Route B — Prefix / interval discrepancy.**  Define cyclic discrepancy relative
to the row density or relative to the mechanical support count:

```math
D_w(I)=O_w(I)-O_A(I),
```

where `O_w(I)` counts `1`s in a cyclic interval `I`.  The mechanical word is
balanced, so large discrepancy is exactly an outside-corridor certificate.  A
first target is:

```math
\exists I\text{ with } |D_w(I)|\ge k
\quad\Longrightarrow\quad
m_A-m(w)\ge c k-O(1).
```

A weaker but likely more realistic version is a dichotomy:

```math
|D_w(I)|\ge k
\Longrightarrow
\begin{cases}
\text{floor loss},\\
\text{or a compensating near-null pair structure.}
\end{cases}
```

This is one of the most promising routes because it turns outside-corridor
behavior into a concrete interval-product defect.

**Route C — Gap/run defect.**  Mechanical support gaps are as even as possible.
A generic word can contain long zero runs, long one runs, or large imbalance of
`A=10` and `B=110` blocks.  Such defects should create either immediate low
entry, large centered defect, or a local multiplier imbalance.  The target is a
coarse theorem:

```math
\text{large run/gap defect}
\Rightarrow
\text{floor loss or immediate integer-inadmissibility}.
```

This route may be less sharp than discrepancy, but it can isolate easy branches
before the delicate near-mechanical analysis.

**Route D — Cyclic Green response around the mechanical word.**  After choosing
and proving a cyclic alignment convention, write a word as a perturbation of
the mechanical word:

```math
w=A+\Delta w,
\qquad
\sum_j \Delta w_j=0.
```

Changing a bit changes both the affine coefficient and translation.  Therefore
the exact profile-difference recurrence and its forcing term must be derived
before using a Green representation.  The intended form is

```math
z_{j+1}=a_j z_j+F_j,
```

and hence a Green representation

```math
z_j=\frac{1}{1-A_*}\sum_k R_{k+1\to j}F_k.
```

The desired source-response theorem is:

```math
\Delta w\ne 0
\quad\Longrightarrow\quad
\min_j z_j\le -\Phi(\Delta w),
```

unless `\Delta w` belongs to a structured near-null class.  This route is highly
compatible with the existing Layer 2 machinery: source pairs, reflected
minimizers, two-arc kernels, and transport cancellation already appear there.

**Preferred initial attack.**  Combine Route B and Route D:

1. prove that outside the mechanical corridor gives a large interval discrepancy
   or separated source pair;
2. feed that discrepancy/source into the cyclic Green response;
3. prove floor loss unless the perturbation has near-null cancellation;
4. classify the near-null cancellation class as the next parent-anchor atlas
   target.

In short:

```math
\text{outside mechanical corridor}
\Rightarrow
\text{interval discrepancy / source pair}
\Rightarrow
\text{Green-response damage}
\Rightarrow
\text{floor loss},
```

with the residual near-null cases becoming the precise survivor class for
Layer-2-like obstruction.

**Status.**  Research direction.  Routes B and D look most aligned with the
current machinery.  Route A may recover quantitative AB minimax stability.
Route C may close coarse complement branches quickly.


### Entry 2 — Minimal data collection for Route B + D

**Purpose.**  Generate evidence for the bridge theorem shape:

```math
\text{outside mechanical corridor}
\Rightarrow
\text{interval discrepancy / source mismatch}
\Rightarrow
\text{Green-response floor loss}.
```

**Experiment shape.**  For near-critical analogue rows `(n,u)`, enumerate or
sample cyclic words `w` with $|w|_1=u$ and compare each word to the mechanical
necklace.  Small rows are analogues, not actual Layer 0 survivors.  Record exact
floor data, normalized floor loss, $G_A^-(w)$, $nG_A^-(w)$,
`weighted_loss_bits`, optimally aligned cyclic discrepancy, and coarse run/gap
defects.  Do not report a parent-anchor/atlas match until its membership
predicate is defined, and do not report a Green quantity until the exact
algebra requested below is proved and regression-tested.  Sort by smallest loss
at each defect level.  The key object is the lower envelope:

```math
L(k)=\min\{m_A-m(w):\operatorname{Def}_{\mathrm{mech}}(w)\ge k\}.
```

If `L(k)` grows, it suggests an algebraic floor-loss theorem.  If it stays
small, the near-minimizers are the near-null survivor class and should be
inspected as possible parent-anchor atlas cells.

**Status.**  Data-design note.  Keep the search broad and agent-directed; the
important output is the discrepancy/loss lower envelope and the structure of
near-null exceptions.

### Entry 3 — Same-row Green identity and constrained code plan

**Purpose.**  Pin the exact algebra needed before reporting Green-response
metrics in the bridge probe.

For a fixed row `(n,u)`, evaluate every rooted rotation of the mechanical
necklace against a same-row word $w$, so $|w|_1=|A|_1=u$.  Alignment is
metric-specific: report separate minimizing rotations for $G_A^-$, cyclic
Hamming/exchange distance, and cyclic interval discrepancy.  Ties use the
smallest rotation index.  Green reconstruction uses the $G_A^-$-minimizing
rotation and must record that rotation explicitly.  Use the profile recurrence

```math
X_{j+1}^{w}=a_j^wX_j^w+b_j^w,
\qquad
a_j^w=\frac{1+2w_j}{2},
\qquad
b_j^w=\frac{w_j}{2}.
```

Define `z_j=X_j^w-X_j^A`.  Taking the candidate word `w` as the homogeneous
coefficient word gives the exact recurrence

```math
z_{j+1}=a_j^w z_j+F_j,
```

with mismatch forcing

```math
F_j=(w_j-A_j)\left(X_j^A+\frac12\right).
```

Let

```math
R^w_{r\to s}=\prod_{i\in(r\to s)}a_i^w,
\qquad
A_* = \prod_{j=0}^{n-1}a_j^w=\frac{3^u}{2^n}.
```

The cyclic solution should reconstruct the exact profile difference by

```math
X_j^w-X_j^A
=
\frac{1}{1-A_*}
\sum_{k=0}^{n-1}
R^w_{k+1\to j}
(w_k-A_k)\left(X_k^A+\frac12\right).
```

**Convention.**  Homogeneous transport uses the candidate word `w`; forcing is
measured against the aligned mechanical word `A`.  This keeps the source term in
known AB/mechanical coordinates.  Using `A` as homogeneous word is possible but
less useful because the forcing then depends on `X^w`.

**Required tests.**  Before using Green metrics, compare exact `Fraction`
profiles against both the recurrence and Green reconstruction for exhaustive
small rows and for both mismatch types `(w_j,A_j)=(0,1)` and `(1,0)`.  Only after
these pass should the probe report Green minimum, argmin, source-pair, or
near-null classifications.

**Caution.**  Keep the established object and proposed object distinct:

```text
established: mechanical necklace A and its rotations/factors;
future: near-mechanical corridor / survivor atlas for arbitrary words.
```

**Status.**  Algebra checkpoint.  This identity is the prerequisite for the
Green component of Entry 3; the non-Green loss/defect probe can proceed without
it.

**Code plan**  Build one fixed-row bridge probe by reusing the existing
necklace, AB-swap-shell, exact cocycle-profile, `weighted_loss_bits`, and
centered-$G_A^-$ helpers.  The first version must:

1. exhaust canonical fixed-weight necklaces only for explicitly bounded small
   rows (default $n\le24$, $u=\lfloor n/\log_2 3\rfloor$), and use a fixed
   seed with capped random samples and AB swap shells for larger requested rows
   (default shell radius at most $4$; no uncapped enumeration);
2. evaluate every AB rotation and emit separate minimizing rotations for
   $G_A^-$, Hamming/exchange distance, and cyclic interval discrepancy, using
   the $G_A^-$ minimizer for Green reconstruction;
3. emit exact $m(w)$ and $m_A$, normalized floor loss, $G_A^-(w)$,
   $nG_A^-(w)$, `weighted_loss_bits`, cyclic interval discrepancy, exchange or
   Hamming distance, and run-defect masses;
4. produce per-row lower envelopes and retain the extremizing words at each
   defect level;
5. stream progress and write CSV, log, and one cross-linked Markdown summary
   under `working_data/`;
6. omit parent-anchor coverage claims and actual-survivor language.

**Green-response algebra request.**  Before adding Green metrics, prove an exact
same-row identity for the aligned profiles $X_w$ and $X_A$.  It must specify
which word supplies the homogeneous coefficients, give the bit-mismatch forcing
term, solve the cyclic boundary condition, and reconstruct

```math
X_w(t)-X_A(t)
```

at every phase.  Add focused tests comparing the recurrence and Green
reconstruction with exact `Fraction` profiles for exhaustive small rows and for
each mismatch type $(w_t,w_t^{\mathrm{AB}})=(0,1)$ and $(1,0)$.  Only after
those identities pass should the probe report Green minimum, argmin,
source-pair, or near-null classification.

**Status.**  Reasonable implementation request after the alignment convention,
row bounds, and output schema are fixed.  The Green component is blocked on the
algebra above; the non-Green loss/defect probe can proceed independently.

### Entry 4 — Bridge findings and severity checkpoint

**Current proved scope.**  The established Layer 1 object is one mechanical AB
necklace per row, together with its rooted rotations, local factors,
determinant addresses, and selected parent-anchor row families.  Rotations are
roots of the same cyclic word, not additional parity arrangements.
Parent-anchor coordinates have only been constructed for this mechanical AB
profile; they do not currently define channels for non-AB words in the same
row.  Conditional on the AB-specific feasibility implication, the required
parent selection, and the internal Layer 2 debts, the current Layer 1→2
mechanism excludes the mechanical AB necklace in the selected row families,
equivalently all rooted rotations of that same necklace.  It does not presently
exclude any non-AB word in the same row.

Thus even complete closure of the current Layer 2 algebra would not by itself
prove cycle exclusion.  The missing cycle-facing implication is

```math
\text{arbitrary integer-cycle word}
\Longrightarrow
\text{a word class covered by the obstruction}.
```

**Bridge-probe findings.**  The exact small-row censuses and sampled rows through
$(233,147)$ show a consistent split:

1. no tested non-AB word has $G_A^-(w)=0$;
2. the closest non-AB competitors are localized one-exchange words with cyclic
   Hamming distance $2$, exchange distance $1$, discrepancy $1$, and run-defect
   masses $(1,1)$;
3. these words retain almost all of the AB floor:

   ```math
   1-\frac{m(w)}{m_A}=\Theta\!\left(\frac1n\right);
   ```

4. their centered defect is also at the stability scale,

   ```math
   G_A^-(w)=\Theta\!\left(\frac1n\right),
   \qquad
   nG_A^-(w)\approx 1.2\text{--}1.5
   ```

   on the current panels;
5. discrepancy at least $2$ produces much larger observed relative floor loss,
   suggesting that the discrepancy-one shell is the principal near-null class;
6. the same-row Green identity reconstructs the exact profile difference on
   all $46{,}403$ mixed-panel records and all $4{,}000$ row-$(233,147)$ records.

These observations support a possible quantitative isolation theorem but do
not supply a cycle-facing exclusion.  An $O(1/n)$ relative floor loss leaves

```math
m(w)\approx\left(1-\frac cn\right)m_A,
```

which may remain far above $2^{71}$ on a survivor row.  Strict AB minimax loss
alone is therefore insufficient.

**Two possible recovery routes.**

1. **Exact AB isolation by a constant gap.**  Prove both

   ```math
   \text{integer cycle}
   \Longrightarrow
   nG_A^-(w)\le C_{\mathrm{cycle}}
   ```

   and

   ```math
   w\ne w_{\mathrm{AB}}
   \Longrightarrow
   nG_A^-(w)\ge c_*,
   \qquad
   c_*>C_{\mathrm{cycle}}.
   ```

   The second statement is suggested by the data, with the one-exchange family
   likely determining the sharp constant.  The first statement is the missing
   cycle-import/stability theorem and currently has no proof.

2. **Generalized obstruction atlas.**  First define word-dependent analogues of
   the parent-anchor coordinates, then extend the obstruction from the exact AB
   necklace to the discrepancy-one near-null family and eventually to every
   class surviving a proved far-from-AB loss or inadmissibility theorem.

**Severity.**  This is a critical structural gap, not a final algebraic debt.
The current Layer 2 work remains mathematically useful as a conditional
obstruction of the mechanical AB necklace, but it has no established universal
application to hypothetical cycles.  The program cannot be described as a
Collatz proof unless one of the two recovery routes supplies a theorem covering
arbitrary integer-cycle words.  The immediate research priority is the
cycle-facing upper bound or a word-uniform obstruction extension; further
refinement of the existing exact-AB argument alone does not close the global
problem.

### Entry 5 — AB-Isolation Interface Audit And Current Debt Matrix

The canonical AB-rooted loss synthesis resolves the old rotation-coverage
question but does not make the existing IA obstruction chain universal.
Divisibility at one maximum-walk root is the complete lattice criterion, so
every hypothetical cycle necklace has a lossless legal bridge representation.
The remaining question is nonattainment of the required loss residue, possibly
after proving stronger structural restrictions.

#### Resolved interfaces

1. **Mechanical numerator and AB minimum.**  The zero bridge is the
   lower-mechanical AB word at the trough root in the AB minimax mechanical
   equality case.  Hence

   ```math
   M_{u,z}=\rho_{\min}(w_A)=Dm_A.
   ```

2. **Maximum-root choice.**  Any deterministic maximum-walk root is
   arithmetically lossless because divisibility propagates through rotations.
   The minimum-$F$ plateau tie-break is a data convention that maximizes the
   visible rooted loss; it is not a prerequisite for the residue theorem.

3. **Primitive reduction.**  A hypothetical cycle written at its least period
   has a primitive parity necklace.  A repeated word $w=v^k$ has the same
   affine fixed point as $v$, so it cannot be the least period.  This does not
   prove that every row's minimum-loss singleton is primitive.

4. **Layer 0 lower coordinate.**  Barina's verified basin supplies the current
   cycle-facing condition that the minimum coordinate of a hypothetical
   nontrivial cycle is not below $2^{71}$.  The resulting Layer 0 survivor
   domain

   ```math
   0<\varepsilon(n,u)\le\frac{z}{2^{71}}
   ```

   is an infinite symbolic strip, not a finite list of actual rows.  Any
   computed panel must state its independent finite or generated domain.

5. **Residue versus carry.**  The congruence

   ```math
   \mathcal D_{\mathrm{AB}}\equiv M_{u,z}-D\pmod{2D}
   ```

   is already the complete one-root integer-admissibility criterion.  Carry,
   closure-gap, and selector coordinates may expose a proof of nonattainment,
   but they are not logically independent arithmetic filters unless a new
   theorem proves an additional restriction in the bridge domain.

#### Current debt matrix

| Interface or target | Current status | Exact remaining debt |
|---|---|---|
| Legal maximum-rooted bridge language | Proved | None at rooted level |
| Unrestricted loss and support walls | Proved | Structural amplification needed for full-width exclusion |
| Primitive cycle reduction | Proved | Classify primitive status of minimizing bridge templates |
| Canonical plateau tie-break | Optional for arithmetic; used for unique data | Relate minimizing templates to the fixed data convention when needed |
| Layer 0 width | Proved import with $2^{71}$ basin threshold | Seek stronger cycle-facing lower bounds or amplify the admissible-word loss |
| Layer 0 survivor rows | Infinite symbolic domain | Define every computed or theorem-controlled row panel explicitly |
| Exact residue bands | Proved complete lattice criterion | Prove nonattainment for legal primitive bridges |
| Carry / closure-gap interface | Exact local identities exist | Derive a bridge- or rank-conditioned obstruction; do not double-count it as independent of divisibility |
| Zero bridge / AB channel | Mechanical word identified exactly | Existing AB obstruction remains conditional on unresolved Layer 2 debts |
| AB narrow-proof status | Repository sources conflict | Reconcile the merged proof's open-debt table with later Layer 2 result claims before citing closure |
| One-interval and rank-two routing | Proposed | First prove bandwise rank exhaustiveness, then formulate word-dependent obstruction cells |
| RLL routing | Supporting exact infrastructure | Supply a theorem placing a residual bridge family under an RLL closure result |
| Full-width strong wall | Open central target | Use primitivity, residue structure, cyclic closure, or proof-useful carry coordinates to amplify beyond $O(m_A/u)$ |

The navigation claim that the AB narrow proof was complete has been corrected
to match the canonical merged proof, which explicitly retains Layer 2 debts.
This correction is about theorem status only.  It does not privilege the old
Layer 2 plan: a stronger global residue or loss theorem may supersede the
conditional AB channel entirely.

### Entry 6 — Interim Obstruction-First Reorientation

The current IA program no longer treats a genuine Layer 0 survivor row, a
universal parent-anchor import, or a full RLL theorem as a required waypoint.
The intended closure now separates four objects:

```math
X_{\mathrm{known}}=2^{71},
\qquad
X_{\mathrm{IA}}\text{ (required basin interface)},
\qquad
N_0\text{ (uniform row onset)},
\qquad
n<N_0\text{ (finite certificate domain)}.
```

The working scale hypotheses are $X_{\mathrm{IA}}\approx10^4$ and
$10^3\lesssim N_0\lesssim10^4$; neither is an established theorem.  The
program loop is exact tractable data, obstruction mechanics, a row-uniform
theorem, and only then a finite base-case certificate.

The sparse canonical-loss foundation has also advanced beyond Entry 5.  Exact
one-interval and two-token syndromes are proved, every legal singleton is
primitive, and singleton canonical rerooting is explicit and unique.  These
facts narrow the immediate algebraic target to admissibility-conditioned
structural amplification and familywise residue nonattainment in bands where
the support theorem proves sparse-family exhaustiveness.

The canonical AB proof conflict is now recorded without upgrading its theorem
status.  Later Layer 2 results and the proof-sequence extraction claim proofs
of Lemma N and Lemma P; the canonical merged proof has not integrated or
hypothesis-audited them.  They remain integration debts for canonical theorem
citation.  LB, B0, and TC remain open or conditional, so AB mechanical
exclusion is not an unconditional repository theorem.

Current program status and routing now live in
[`integer-admissibility-directions.md`](../integer-admissibility-directions.md)
and
[`ia-current-debt-matrix.md`](../ia-current-debt-matrix.md).  ABC,
carry/selector, low-entry, and RLL results are replaceable obstruction modules,
activated only when a proved interface places an unresolved original word in
their scope.

### Entry 7 — Archival Handoff

Date: 2026-07-15

This ledger is complete and archived.  Its current program orientation and
interface debts are maintained in `../integer-admissibility-directions.md` and
`../ia-current-debt-matrix.md`.  Its exact arbitrary same-row Green identity
has been promoted as L2-R4A in
`../abc/layer2/abc-layer2-results.md`.  The two probe rounds remain preserved
in `working_data/cycle_bridge/` with their raw records, logs, and factual
summaries.  Earlier entries remain unchanged as the historical work record.
