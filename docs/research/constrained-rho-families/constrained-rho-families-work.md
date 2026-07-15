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

- [`summary`](../../../working_data/constrained_rho_families/canonical_floor_loss_n12_20260714.md);
- [`necklace records`](../../../working_data/constrained_rho_families/canonical_floor_loss_records_n12_20260714.csv);
- [`row summaries`](../../../working_data/constrained_rho_families/canonical_floor_loss_rows_n12_20260714.csv);
- [`detached log`](../../../working_data/constrained_rho_families/canonical_floor_loss_n12_20260714.log).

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

- [`extended census`](../../../working_data/constrained_rho_families/canonical_floor_loss_n18_20260714.md);
- [`low-loss summary`](../../../working_data/constrained_rho_families/low_loss_templates_n18_20260714.md);
- [`top-five records`](../../../working_data/constrained_rho_families/low_loss_top5_n18_20260714.csv);
- [`family counts`](../../../working_data/constrained_rho_families/low_loss_families_n18_20260714.csv);
- [`detached log`](../../../working_data/constrained_rho_families/low_loss_templates_n18_20260714.log).
