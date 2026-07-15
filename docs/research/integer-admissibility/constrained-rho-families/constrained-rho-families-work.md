# Constrained Word–$\rho$ Families — Work Ledger

Date started: 2026-07-14  
Status: active append-only work ledger

This ledger records new derivations and computation for canonical AB-rooted
gap words, exact floor loss, and constrained attainable $\rho$ families.
Append sequentially numbered entries at EOF.  Stable results belong in
[`constrained-rho-families-results.md`](./constrained-rho-families-results.md),
and the current queue belongs in
[`constrained-rho-families-directions.md`](./constrained-rho-families-directions.md).

Every probe must stream durable output, run detached under `screen`, and have
a cross-linked summary in `working_data/` as required by `AGENTS.md`.

## Seed Context

The arithmetic cycle criterion is classical.  Lagarias proved the rational
cycle framework and denominator criterion in 1990; the repository theory
index already records this result.  The repository's later sparse cyclic
Smith normal form theorem independently shows that the integer lattice
cokernel is cyclic of order $|D|$.  These are foundations, not discoveries of
this ledger.

For a gap word $g$ in a positive-denominator row, divisibility of one rooted
translation numerator by $D$ propagates to every rotation.  Hence IA may
choose one deterministic maximum-walk root satisfying the AB prefix floor and
test

```math
D\mid F_{r_{\mathrm{AB}}}(g).
```

Writing

```math
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P_{r_{\mathrm{AB}}}(t),
```

the same condition is

```math
\mathcal D_{\mathrm{AB}}(g)
\equiv
M_{u,z}-D
\pmod{2D}.
```

The research object is therefore the image of legally constrained canonical
bridges under the exact weighted loss map.  RLL remains available as
supporting comparison and rigidity infrastructure, but its full conjecture
is not the governing target.

## Entry 1: Program Branch From Generalized RLL

The generalized $\rho$ local-ladder program served its intended exploratory
role.  It established the exact local-transfer criterion, return and plateau
normal forms, terminal-full reductions, column-floor monodromy, a positive
separable Green kernel, and a detailed map of failed and surviving convexity
principles.  Those results now function as an upstream structural library.

The branch point is arithmetic.  Rotation invariance of integrality permits a
lossless canonical AB root, and the rooted numerator has the exact defect
form

```math
F_{r_{\mathrm{AB}}}(g)=\sum_tc_t2^{-L_t}.
```

Thus the next program studies constrained word–$\rho$ families through legal
bridge language, exact AB-relative floor loss, and attainable residues.  The
full rowwise ascent theorem for $R(g)$ is neither assumed nor required.

Initial implementation target: construct canonical bridges and invert them
back to rooted gap words; then enumerate the exact low-order loss spectrum
with primitive status, tie type, bridge statistics, and distance to the
required residue modulo $2D$.

## Entry 2: Exact Canonical Bridge And Loss Census Through $n=12$

The first probe exhaustively enumerated every gap necklace in all $43$
positive-$D$ rows with $2\le n\le12$.  It selected the deterministic
maximum-walk, minimum-$F$ AB root, constructed $L$, inverted the bridge, and
computed the exact loss and required residue modulo $2D$.

All $608$ bridges reconstructed their canonical rooted words, and every
weighted bridge formula equaled $M_{u,z}-F_r$.  The census found six exact
admissibility hits, all all-one repetitions of the trivial cycle; the only
primitive hit was $g=(1)$.  No nontrivial residue hit occurred.

Each row had exactly one zero-loss necklace, and all canonical losses were
pairwise distinct.  The latter is an exact consequence of rational-itinerary
uniqueness rather than a finite-range coincidence: loss determines $F_r/D$,
which determines the rooted parity word.  Therefore the loss spectrum is a
lossless encoding of canonical rooted words.  Subsequent work must seek
compression in family formulas and residue recurrences, not equal-loss
collisions.

The canonical AB root equaled the global $\rho$-minimum root in $589/608$
records and differed in $19/608$.  Rooting was unique at the maximum walk in
$520$ records; $65$ had a maximum plateau with a unique minimum-$F$ choice,
and $23$ retained an $F$ tie.  These cases confirm that canonical rooting is
arithmetically lossless even where it does not coincide with the RLL root.

Artifacts:

- [`summary`](../../../../working_data/constrained_rho_families/canonical_floor_loss_n12_20260714.md);
- [`necklace records`](../../../../working_data/constrained_rho_families/canonical_floor_loss_records_n12_20260714.csv);
- [`row summaries`](../../../../working_data/constrained_rho_families/canonical_floor_loss_rows_n12_20260714.csv);
- [`detached log`](../../../../working_data/constrained_rho_families/canonical_floor_loss_n12_20260714.log).

## Entry 3: Lowest-Loss Primitive Templates Through $n=18$

The extended exact census contains $26{,}911$ necklaces in all $99$
positive-$D$ rows through $n=18$.  The nine exact residue hits are precisely
the all-one repetitions of the trivial cycle, with no nontrivial hit.

The template extractor retained the five lowest positive primitive losses in
each row.  In the IA AB strip it emitted $119$ records.  Of these, $68$ are
single unit spikes, $114$ have binary height, and $94$ have one positive
excursion.  Restricting to $n\ge12$ gives $80$ records: all $80$ have binary
height, $50$ are single unit spikes, and $60$ have one positive excursion.

The rank-one pattern is sharper.  In every one of the $26$ audited AB-strip
rows, the minimum positive primitive loss is a single unit spike $L=e_p$.
Its exact loss and gap perturbation are

```math
\mathcal D_{\mathrm{AB}}(e_p)
=2^{p+\lfloor pz/u\rfloor-1}3^{u-1-p},
\qquad
\delta g=(-1,+1)
```

across the boundary at $p$.  Every general emitted template was also stored
as an exact sum of factored terms

```math
\left(2^{L_t}-1\right)
2^{t+\lfloor tz/u\rfloor-L_t}3^{u-1-t}.
```

The singleton formula is exact; its universal rank-one optimality remains a
theorem target.  The next theoretical issue is the interaction between a
formal excursion-start spike and the canonical maximum-plateau, minimum-$F$
tie-break.

Artifacts:

- [`extended census`](../../../../working_data/constrained_rho_families/canonical_floor_loss_n18_20260714.md);
- [`low-loss summary`](../../../../working_data/constrained_rho_families/low_loss_templates_n18_20260714.md);
- [`top-five records`](../../../../working_data/constrained_rho_families/low_loss_top5_n18_20260714.csv);
- [`family counts`](../../../../working_data/constrained_rho_families/low_loss_families_n18_20260714.csv);
- [`detached log`](../../../../working_data/constrained_rho_families/low_loss_templates_n18_20260714.log).

## Entry 4: AB-Isolation Algebra And Scaling Correction

The 2026-07-14 theory synthesis converted the low-loss observations into a
short exact rooted-bridge theory.  The mechanical increments

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor
```

give the inverse $g_t=a_t+L_t-L_{t+1}$.  Endpoint zero, nonnegative integral
heights, and $L_{t+1}\le L_t+a_t$ are necessary and sufficient for a legal
maximum-rooted gap word.  This closes the basic legal-bridge language debt
without imposing primitivity or the canonical plateau tie-break.

The weight bound $c_t/3^{u-1}>1/2$ then gives a strict loss of more than
$3^{u-1}/4$ for every positive support phase.  It yields the universal
nonzero-bridge wall, the support wall, and the bandwise law

```math
s<12(\lambda-1)(\alpha_{u,z}+2j)
```

at the $j$th admissible residue band.  This proves a large forbidden stack and
low structural complexity near the AB ceiling.

The exact level expansion

```math
\mathcal D_{\mathrm{AB}}(L)
=\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}c_t
```

decomposes every bridge into a laminar family of directed interval transfers.
It supplies a common exact coordinate for later sparse residue, carry, Layer
2, and residual RLL work.

The rank-one census observation also splits into a theorem and two remaining
refinements.  Over all legal maximum-rooted bridges, the minimum positive loss
is exactly

```math
\min_{a_{p-1}=1}\frac{c_p}{2},
```

realized by a singleton.  Whether a minimizing singleton is primitive and
selected by the fixed canonical plateau tie-break remains separate.

Finally, the AB minimax mechanical equality case confirms
$M_{u,z}=\rho_{\min}(w_A)=Dm_A$.  The resulting scaling calculation gives
$G_0/m_A\asymp1/u$ near criticality.  Thus the unrestricted wall is severe in
absolute band depth but does not by itself span the full interval to a fixed
verified-basin threshold.  The active stronger target is structural
amplification after primitivity and exact residue compatibility, unconstrained
by the repository's current proof architecture.

The dated non-authoritative synthesis and claim register are preserved in
[`../snapshots/ia-ab-isolation-synthesis-2026-07-14.md`](../snapshots/ia-ab-isolation-synthesis-2026-07-14.md).

## Entry 5: Exact Width-And-Band Panels

A compressed Christoffel evaluator now computes the lower-mechanical parity
numerator by batched Stern--Brocot composition without expanding the word.  A
second min-plus summary computes the exact eligible singleton phase and loss.
Focused tests compare both outputs with explicit words and weights on all small
binary-gap rows in their test ranges.

The streaming width-and-band probe records the exact denominator, mechanical
numerator, singleton threshold, required residue, first band at or above the
threshold, verified-basin width, and support caps.  Three detached panels
completed:

- $26$ positive-$D$ AB-strip rows through $n=18$;
- $4{,}369$ such rows through $n=256$;
- six declared existing IA rows from $(233,147)$ through
  $(1{,}569{,}221,989{,}944)$.

All $4{,}401$ rows have $m_A<2^{71}$, so all have empty residue windows above
the imported verified-basin lower coordinate.  In the $n\le256$ panel, the
first residue band was already at or above the singleton threshold in $4{,}187$
rows and had positive index in $182$, with maximum index $8$.  In the six-row
large panel the first-band indices were $8$, $1$, $3{,}053$, $15{,}160$,
$861{,}230$, and $0$; four first eligible bands had support cap $1$, one had
cap $2$, and one had cap greater than $3$.

The largest exact row completed in $23.7$ seconds.  Compressed composition
removes explicit word expansion, but exact $D$, numerator, and residue fields
still require $\Theta(n)$ bits.

Artifacts and the exact factual tables are cross-linked in the single series
[`compute summary`](../../../../working_data/constrained_rho_families/ia_width_band_summary_20260714.md).

## Entry 6: Threshold And Symbol-Scope Clarification

The finite-certificate architecture has two independent thresholds.  The
verified-basin threshold $X_{\mathrm{ver}}$ is a bound on starting values; the
available imported result is Barina's $X_{\mathrm{ver}}=2^{71}$, while the
stronger strategic hypothesis is that a sharp IA obstruction would need only
$X_{\mathrm{ver}}\approx10^4$.  Separately, $N_0$ is a proposed row-length
onset beyond which a uniform algebraic obstruction applies, plausibly at a
scale between $10^3$ and $10^4$.  Computation below $N_0$ would certify only
the finite base cases left by that theorem.  A genuine Layer 0 survivor row is
not part of this architecture.

The repo-wide symbol audit also found three collisions in the initial
AB-isolation notation.  Current theorem-facing documents now use

```math
\Lambda_{n,u}=\frac{2^n}{3^u},
\qquad
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}=M_{u,z}-F_r.
```

These replace bare $\lambda$, mechanical $c_t$, and rooted-loss
$\mathcal D_{\mathrm{AB}}$, respectively.  The old forms remain in previous
append-only entries and the immutable synthesis snapshot for provenance.  The
canonical mapping and remaining scoped-symbol debts are recorded in
[`../terminology-cleanup.md`](../terminology-cleanup.md) and the project symbol
glossary.

## Entry 7: Exact One-Interval And Two-Token Algebra

The next sparse-family debt closes without an expanded census.  For
$W[p,q)=\sum_{t=p}^{q-1}\omega_t$, a unit interval
$L=\mathbf1_{[p,q)}$ is a legal maximum-rooted bridge exactly when
$a_{p-1}=1$.  It transfers one zero from boundary $p-1$ to boundary $q-1$,
has loss $W[p,q)/2$, and meets the integer-admissibility residue exactly when

```math
W[p,q)\equiv2(M_{u,z}-D)\pmod{4D}.
```

Counting connected interval components across all bridge levels defines a
token rank with a complete rank-two classification.  The tokens are either
two strictly disjoint level-one intervals or one level-two interval nested
inside a level-one interval.  Each token start must occur after a mechanical
rise.  The respective exact losses and residue syndromes are

```math
\frac12(W_1+W_2),
\qquad
W_1+W_2\equiv2(M_{u,z}-D)\pmod{4D},
```

and

```math
\frac12W_1+\frac14W_2,
\qquad
2W_1+W_2\equiv4(M_{u,z}-D)\pmod{8D}.
```

The interval sum itself factors as a power-of-two phase, a power-of-three
suffix, and the translation numerator of the corresponding mechanical
factor.  Result R11 records the exact endpoint conditions, factor formula,
and proof.  It does not impose primitivity or the canonical maximum-plateau
tie-break.  No new computation was needed for this algebraic classification.

## Entry 8: Singleton Primitivity

The primitive half of the rank-one refinement is unconditional.  A legal
singleton has

```math
g-a=-e_{p-1}+e_p.
```

If $g$ repeated $k>1$ times, then $k$ would divide both $u$ and $z$.  The
mechanical increment word $a$ would share the corresponding period, forcing
the two-signed-entry vector $g-a$ to repeat $k$ times.  That is impossible.
Thus every legal singleton gap word, and hence its cyclic parity word, is
primitive.  Result R12 records the full proof.  Only the canonical
maximum-plateau tie-break remains in the singleton refinement debt.

## Entry 9: Exact Singleton Canonicalization

The plateau tie-break for singleton bridges is also exact.  With
$d=\gcd(u,z)$ and primitive mechanical period $u_0=u/d$, the maximum-walk
rerootings of a singleton at phase $p$ are precisely singleton bridges at the
positive phases congruent to $p$ modulo $u_0$.  Their weights grow by

```math
\frac{2^{(u+z)/d}}{3^{u/d}}>1
```

between successive occurrences.  The canonical minimum-$F$ rule therefore
selects a unique root: the final phase in that congruence class.  Result R13
records the proof from the centered-walk maximum condition.  This closes
canonical rerooting within the singleton family, while leaving the stronger
claim that the globally least positive canonical bridge must be a singleton
open outside the certified C2 range.

## Entry 10: Basin-Interface Notation Correction

The earlier $X_{\mathrm{ver}}$ notation conflated an imported theorem with an
IA requirement.  Current strategy documents instead distinguish

```math
X_{\mathrm{known}}=2^{71}
```

as the available Barina verification ceiling from $X_{\mathrm{IA}}$, the
starting-value cutoff that the obstruction architecture actually needs.  The
working hypothesis is $X_{\mathrm{IA}}\approx10^4$.  This is not a proposed
new verification result: Barina already supplies much more than that cutoff.
The algebraic burden is to prove a uniform obstruction after an onset
$N_0$ plausibly on the separate row-length scale $10^3$–$10^4$.

## Entry 11: Compressed Interval-Syndrome Evaluator

The R11 factor formula now has a reusable exact implementation in
`collatz.christoffel.mechanical_interval_weight_sum`.  It represents the
lower-mechanical increment word as a compressed concatenation/repetition
program, slices only the requested interval, and evaluates the existing affine
monoid.  It can return the full integer $W[p,q)$ or reduce every composition
modulo a requested modulus for direct syndrome work.

Focused tests compare every interval in all rows with $2\le u<16$ against
explicit mechanical weights and independently check modular output.  All six
tests in `tests/test_christoffel.py` pass, and focused Ruff checks are clean.
No new row census was launched.
