# Constrained Word–$\rho$ Families — Work Ledger

Date started: 2026-07-14  
Status: closed after Entry 24; continued by
[`constrained-rho-families-work-02.md`](./constrained-rho-families-work-02.md)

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

## Entry 12: Cycle-Facing Wall Refinement

External theory review sharpened the interface between the completed rooted
isolation package and cycle exclusion.  The rank-zero family is now closed:
for $L=0$, the one-positions are $\lfloor tn/u\rfloor$; Knight excludes the
coprime upper-Christoffel case, while the non-coprime word is a proper power
and contradicts least-period primitivity.  Result F7 records the proof.  The
conditional ABC parent-anchor proof is therefore not needed for zero-bridge
closure.

The exact identity already recorded in Section 4 of the results file is now
promoted to the principal cycle-facing wall:

```math
M_{u,z}-R(g)
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
+
\bigl(F_{r_{\mathrm{AB}}}(g)-R(g)\bigr).
```

Thus canonical rooted loss retains the complete arithmetic test, while root
competition supplies additional nonnegative Archimedean loss.  The imported
cycle domain also removes the earlier need to posit small scales: a
hypothetical nontrivial cycle already has $u>1.375\times10^{11}$ and every
coordinate at least $2^{71}$.  A new finite certificate is necessary only if
an eventual uniform theorem begins above that imported odd-count threshold.

The immediate algebraic target is refined from a monolithic final wall to a
theorem ladder: rank-zero closure; sparse $2$-adic band lifting; a
support/contact dichotomy; contact-to-integer obstruction; and total basin
loss.  Singleton, interval, and rank-two syndromes should first be expressed
as band-index congruences and then studied along continued-fraction or
determinant rays.  The proved asymptotic low-entry theorem is to be audited for
a useful canonical-bridge cap in parallel.  These are theory directions, not
interpretations added to the factual width-and-band compute entry.

## Entry 13: Canonical-Root Low-Entry Audit

The L2B proof supplies more than minimum-root low entry in the current bridge
coordinates. At the canonical maximum-walk AB-floor root,

```math
F_{r_{\mathrm{AB}}}
=M_{u,z}-\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\le M_{u,z},
```

so the same asymptotic upper scale $m_A<2^{B(n)}$ places the canonical cycle
coordinate itself below $2^{B(n)}$. Integrality and $B(n)\le n$ force that
coordinate to equal its least parity-cylinder residue. Thus L2A gives a
zero-address tail at the canonical bridge root without transporting low entry
from the minimum-coordinate root.

For any fixed cap fraction $0<\alpha<1/3$, take an integer cap
$B(n)\ge\alpha n$. If $N=n-C(n)$ and $3B(n)+C(n)<n$, then the suffix length
$N-B(n)$ exceeds $2B(n)$, so L3 pins the suffix entrance to its unique integer
residue. Result F8 records this asymptotic canonical-root low-entry and
suffix-singleton interface.

The simple choice $B(n)=\lceil n/4\rceil$ and $C(n)=0$ satisfies the singleton
inequality for $n\ge13$. The Baker estimate recorded in the cycle-bound notes
also yields the symbolic sufficient condition

```math
\frac23n^{c_1+1}<2^{B(n)}.
```

The remaining debt is quantitative rather than structural. The repository
records an effective Baker lower bound
$|2^n-3^u|\ge\tfrac12n^{-c_1}2^n$ but does not record a numerical value of
$c_1$. It therefore proves existence of an onset $n_0(\alpha)$ but does not
yet permit comparison of that onset with the imported Hercher cycle domain.

## Entry 14: Universal First-Defect Pinning And Prefix–Bulk–Suffix Direction

External theory review strengthened sparse band lifting to a universal legal-
bridge theorem. If $p$ is the first positive bridge phase, the first positive
height is $L_p=1$, and the parity one-bit exponents $t+P(t)$ increase strictly.
The $p$-summand is therefore the unique least-$2$-adic-valuation term in the
exact loss expansion. Results R16–R17 record

```math
v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\right)
=\left\lfloor\frac{pn}{u}\right\rfloor-1=:e
```

for every nonzero legal maximum-rooted bridge, together with exact band
pinning. Writing $r_{u,z}=2r_0$ and
$a_e\equiv-r_0D^{-1}\pmod{2^e}$ gives, for $e\ge1$,

```math
j\equiv a_e+2^{e-1}\pmod{2^e}.
```

In the IA AB strip, $p=1$ is inadmissible. The equivalent first-loss-cylinder
statement for an integer candidate is

```math
x\equiv D^{-1}M_{u,z}\pmod{2^e}.
```

The modulus alone does not imply a large first band: its pinned residue class
may have a small least representative. Singleton, interval, and rank-two
syndromes remain refinements that constrain the odd cofactor after the
universal power of two is extracted.

The supplied cycle-facing direction combines R16–R17 with F8. If $e\ge B$,
then $0\le x<2^B\le2^e$ converts the prefix-cylinder congruence into an exact
integer state or immediate exclusion. If the bridge returns to zero early,
F8 pins the entrance of the long mechanical suffix, while the prefix and
suffix obey the exact two-segment equations

```math
2^Bq_B=3^{u_{<B}}x+\rho_{<B},
\qquad
2^{n-B}x=3^{u_{\ge B}}q_B+\rho_{\ge B}.
```

The proposed residual wall has three branches:

1. **Prefix pinning:** late first loss, $e_-\ge B$, fixes or excludes $x$.
2. **Suffix pinning:** early return to $L=0$ leaves a long mechanical suffix
   with $q_B=r_2(s)$.
3. **Bulk loss:** defects spanning the central region must be handled by
   canonical rooted loss together with root competition.

For a suffix $s$ of length $n-B$, the concrete theorem target is to derive an
affine-prefix upper bound $q_B\le Q_B(L)$ and prove

```math
r_2(s)>Q_B(L)
```

for long mechanical or low-token suffixes outside a controlled exceptional
class. Suggested exception coordinates are continued-fraction address,
determinant ray, anomalously low mechanical-factor residue, parent-anchor
contact, or a short carry word. Such classified exceptions may then enter the
existing ABC, carry, or RLL libraries under their proved hypotheses.

The recorded execution order is: universal valuation and band/cylinder
pinning; odd-part sparse refinements; determinant-ray analysis of the pinned
representative; symbolic prefix–bulk–suffix and suffix-residue obstruction;
and only then selection of a cap fraction $\alpha<1/3$ and extraction of its
numerical Baker onset. No computation was launched because this theory push
does not specify a finite domain, sampling rule, or obstruction predicate for
a neutral run.

## Entry 15: Pinned-Suffix Prefix Completion And Contact-Cut Reduction

The manual-chat GPT theory-agent response supplied on 2026-07-15, beginning
“The next natural algebraic step is stronger than an upper bound
$q_B\le Q_B(L)$,” replaced the proposed affine upper-bound problem at an
early return with an exact residual. Align a cap to the mechanical one-bit cut
$B=b_k=\lfloor kn/u\rfloor$. If the bridge is zero from phase $k$ onward, the
candidate and mechanical words share a suffix $s$. Writing $A=\rho(a)$ for
the mechanical prefix numerator, $S=\rho(s)$, $\ell=n-B$, and
$r_s=r_2(s)$, integer closure pins

```math
h_s=\frac{3^{u-k}r_s+S}{2^\ell},
\qquad
C_B^*=2^Br_s-3^kh_s.
```

R18 records the exact prefix-completion residual

```math
K_B=A-C_B^*
=\frac{\rho(sa)-Dr_s}{2^\ell},
\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}=3^{u-k}K_B.
```

The prefix is therefore not free: a nonzero legal completion requires
$0<C_B^*<A$ and $0<K_B<A$. R19 combines this pin with the universal
first-defect theorem. If $p<k$ is the first positive bridge phase, then

```math
v_2(K_B)=\left\lfloor\frac{pn}{u}\right\rfloor-1,
```

so at most one $p$ is possible and it must satisfy $a_{p-1}=1$. The local
prefix loss and support bound are

```math
K_B=\sum_{t<k}\omega_t^{(k)}(1-2^{-L_t}),
\qquad
s_{<k}<\frac{4K_B}{3^{k-1}}.
```

This yields exact zero-, rank-one-, and rank-at-most-two reductions before
any singleton, interval, carry, ABC, or RLL refinement. The supplied compute
task is an exact contact-cut census applying, in order, the verified-basin,
cap, prefix-range, valuation/eligibility, and support/rank-one tests.

F8 is not a hypothesis in this repository. It is an asymptotic theorem proved
from R1, F5, and imported low-entry theorems. Its explicit onset remains
unextracted, so any moderate finite census is recorded only as a structural
diagnostic and not as a test of F8.

## Entry 16: Exact Contact-Cut Census

The streaming probe `tools/probe_ia_contact_cut.py` evaluated the exact R18
quantities $r_s,h_s,C_B^*,K_B$, independently checked both formulas for
$K_B$, and applied the necessary tests in the prescribed order. The complete
all-cut panel covered every positive-$D$ IA AB row through $n=256$ and every
mechanical one-bit cut $B=\lfloor kn/u\rfloor$ with $3B<n$: $4{,}369$ rows
and $138{,}671$ cuts. Of these, $12{,}803$ have $h_s<2^{71}$ and the remaining
$125{,}868$ have $h_s\ge2^B$.

The second panel used the first mechanical one-bit cut at or above
$\lceil n/4\rceil$ on the six declared rows

```math
(233,147),
(1024,646),
(24727,15601),
(125743,79335),
(301994,190537),
(1569221,989944).c
```

All six have $h_s\ge2^{71}$ and $h_s\ge2^B$. Under the ordered test protocol,
none of the combined $138{,}677$ cuts reaches the prefix-range, forced-phase,
or support tests; no outcome is assigned to those later tests.

The runs were detached as `ia_contact_n256` and `ia_contact_large`. The large
run used a separate process to refresh its log and checkpoint every three
seconds during the largest exact row. Full domains, commands, outcomes, and
artifact links are recorded in the single
[`working-data summary`](../../../../working_data/constrained_rho_families/ia_contact_cut_summary_20260715.md).
This is a finite structural diagnostic of R18–R19, not a test of F8 or its
unextracted asymptotic onset.

## Entry 17: Dual Ternary Address And Cross-Radix Suffix Wall

The GPT-theory agent push supplied on 2026-07-15, beginning “The contact-cut
census changes the priority,” identifies the cap gate as logically prior to
prefix completion. In the completed census, no cut passed both
$2^{71}\le h_k$ and $h_k<2^{B_k}$, so the supplied algebra exposes the
structure forced by the second inequality before returning to $K_B$.

For each mechanical suffix $s_k$, R20 promotes the endpoint $h_k$ to a dual
ternary-cylinder address. Unique digits $q_i\in\{0,1,2\}$ satisfy

```math
h_k=h_{k+1}+q_k3^{u-k-1},
\qquad
h_k=\sum_{i=k}^{u-1}q_i3^{u-1-i},
```

together with the exact backward binary-residue recurrence. R21 proves that
cap validity forces a macroscopic carry-free interval. With

```math
c_k=\left\lceil\frac{B_k}{\log_2 3}\right\rceil,
\qquad
t_k=u-c_k,
```

one has

```math
h_k<2^{B_k}
\Longrightarrow
q_k=\cdots=q_{t_k-1}=0
\quad\text{and}\quad
h_k=h_{t_k}.
```

R22 gives the dual singleton. If $L=t_k-k$, $d=B_{t_k}-B_k$, and
$3^L>2^{n-B_{t_k}}$, the intermediate binary suffix residue is pinned exactly
by an independent ternary congruence:

```math
r_{t_k}=r_2(s_{t_k})
=\left[2^{-d}\rho(v_{k,t_k})\right]_{3^L}.
```

The quarter-cap choice has a positive real-valued margin throughout the IA AB
strip. Its uniform explicit ceiling onset is not yet promoted and remains an
elementary algebra debt distinct from F8's Baker onset.

The supplied compute task extends the contact diagnostic with $q_k$, the
first-nonzero carry offset, the forced interval and modulus-domination fields,
both cross-radix residues, and the exact obstruction predicate
$2^{71}\le h_k<2^{B_k}$. Results must distinguish cuts with $B_k\le71$,
structural rows below the mechanical basin ceiling, near-critical ray rows,
and any genuine cross-radix-gap witnesses. Prefix-completion ranks remain
downstream unless a cut survives this suffix gate.

## Entry 18: Dual-Address Contact Diagnostics

The streaming dual-address probe completed two exact panels. Through $n=256$,
it covered all $4{,}369$ positive-$D$ IA AB rows and all $138{,}671$
mechanical one-bit cuts with $3B_k<n$. Exactly $5{,}376$ cuts are cap-valid,
and all have $h_k<2^{71}$; the remaining $133{,}295$ fail the cap. The
cap-valid evidence split is

```math
5{,}236\text{ cuts with }B_k\le71,
\qquad
140\text{ cuts with }B_k>71
\text{ on rows satisfying }M_{u,z}/D<2^{71}.
```

All $5{,}376$ cap-valid cuts satisfy the R21 forced zero run and endpoint
equality. R22's modulus domination holds at $4{,}130$ of them, and every one
of those $4{,}130$ satisfies the exact binary/ternary double pin. No
cross-radix gap witness occurs.

At the aligned quarter-cap on the six declared large rows, all six cuts fail
$h_k<2^{B_k}$. Their first-nonzero ternary-carry offsets are

```math
1,0,0,0,1,0.
```

The modulus-domination inequality holds at all six, but the R21 zero-carry
interval holds at none, so no double-pin conclusion is assigned. Four of the
rows are cataloged cold convergent or semiconvergent rows; two are generic
stress rows. The panel contains no cycle-facing near-critical row with
$M_{u,z}/D\ge2^{71}$.

The runs were detached as `ia_dual_n256` and `ia_dual_large`, with durable CSV
records, logs, checkpoints, and process-level heartbeats for long compressed
arithmetic. Full field definitions, evidence strata, outcomes, and artifact
links are in the single
[`working-data summary`](../../../../working_data/constrained_rho_families/ia_dual_contact_summary_20260715.md).
Testing the genuine near-critical evidence class remains assigned to the
compressed $3$-adic first-nonzero-carry evaluator rather than a full-residue
row census.

## Entry 19: Direct Backward-Recurrence Precision Audit

The recorded compressed-evaluator debt was first audited at the level of the
R20 recurrence. To obtain $r_t\bmod 3^J$ through $c=u-t$ backward odd blocks,
each exact division by $3$ consumes one ternary digit of input precision.
Thus the direct modular implementation requires terminal exponent $J+c$.
For a zero-carry interval of length $L=t-k$, one needs $J=L$, and hence

```math
J+c=(t-k)+(u-t)=u-k.
```

This method-specific result is promoted as R23. It shows that a fixed trial
depth does not compress the direct backward recurrence; it does not rule out
other representations or family-specific recurrences.

The streaming audit `tools/probe_ia_dual_precision_budget.py` recorded this
exact exponent at the aligned quarter-cap for all $101$ positive-denominator
rows in `data/convergents_log2_3.csv`. The catalog contains $57$ rows labeled
`hot_candidate`. The first is

```math
(n,u)=(217976794617,137528045312),
```

where the direct exponent is $103146033983$. The rigorous state-size lower
bound $\log_2 3>3/2$ gives $19{,}339{,}881{,}372$ bytes; the separately labeled
high-precision numerical bit-length estimate is approximately $19.03$ GiB.
The detached run was `ia_dual_precision`; its exact fields, CSV, checkpoint,
log, and wrapper are linked from the single
[`working-data summary`](../../../../working_data/constrained_rho_families/ia_dual_precision_budget_catalog_20260715.md).

## Entry 20: Mixed-Radix Cylinder Pair And No-Lift Program

The GPT-theory agent response supplied on 2026-07-15, beginning “Entry 18
suggests the next step is no longer another contact census,” packages the dual
address into the mixed-radix cylinder pair

```math
\mathcal C(W)=(R(W),H(W)),
```

where $R(W)$ is the least binary parity-cylinder entrance and
$H(W)=T_W(R(W))$ is its ternary endpoint. For $W=UV$, it introduces the unique
binary lift $a\in[0,2^{n_V})$ and ternary lift $b\in[0,3^{u_U})$ defined by

```math
a\equiv(R(V)-H(U))3^{-u_U}\pmod{2^{n_V}},
\qquad
b=\frac{H(U)+3^{u_U}a-R(V)}{2^{n_V}}.
```

The exact composition identities are

```math
R(UV)=R(U)+2^{n_U}a,
\qquad
H(UV)=H(V)+3^{u_V}b.
```

These are promoted as R24. The top $u_U$ ternary carry digits vanish exactly
when $b=0$. R25 proves the stronger no-lift factorization

```math
b=0,\qquad 3^{u_U}>2^{n_V}
\Longrightarrow
a=0,\qquad H(U)=R(V),\qquad
\mathcal C(UV)=(R(U),H(V)).
```

At a cap-valid contact factorization, R26 replaces the separate pinned suffix
and prefix quantities by the cross determinant

```math
\Xi(U,V)=2^BR(U)-3^kH(V),
\qquad
K_B=A-\Xi(U,V).
```

A nonzero legal AB-floor completion requires
$0<\Xi(U,V)<A$. R19's valuation and support consequences apply to this
residual. The cheap parity filter is $H(V)$ odd, and agreement through bit
position $e$ requires $\Xi(U,V)\equiv A\pmod{2^e}$.

The response also proposes R27, iterated no-lift descent. At the real-valued
level, a cap $\alpha$ would transform as

```math
\alpha_j=\frac{1}{\alpha^{-1}-2j}.
```

This recursion is recorded as a direction, not a proved result: its
ceiling-exact factorization and termination conditions remain to be stated.
The requested compute packet has five parts: implement and verify the
cylinder-pair monoid; record recursive block no-lift depth; compare caps
$1/4,1/6,1/8,1/10$; use only compressed block witnesses on the imported
cycle-facing domain; and record lift, bit-length, no-lift-depth, and
cross-determinant behavior along continued-fraction and determinant families.
Prefix-rank computation remains downstream of a cap-gate survivor.

## Entry 21: Cylinder-Pair Monoid Validation

The reusable module `collatz/cylinders.py` now computes exact cylinder pairs
and their binary and ternary lift quotients. Compressed mechanical phase
intervals are supplied by `collatz.christoffel.mechanical_interval_summary`.
The streaming probe `tools/probe_ia_cylinder_pair.py` independently checked
both R24 composition identities and the R25 no-lift implication.

The explicit panel exhausted every split of every binary word through length
$10$, giving $20{,}481$ compositions. The compressed panel evaluated the first
forced contact split for all $37$ positive-denominator continued-fraction
catalog rows with $n\le400{,}000$ at each cap

```math
\alpha\in\left\{\frac14,\frac16,\frac18,\frac1{10}\right\},
```

giving $148$ further compositions. Across all $20{,}629$ records there were no
binary-identity, ternary-identity, or no-lift-implication failures. There were
$5{,}850$ cases with $b=0$; all $188$ that also satisfied modulus domination
obeyed R25. The compressed first-split counts were:

| cap | records | $b=0$ | $b=0$ with domination | exact no-lift match |
|---:|---:|---:|---:|---:|
| $1/4$ | 37 | 2 | 0 | 1 |
| $1/6$ | 37 | 2 | 0 | 2 |
| $1/8$ | 37 | 2 | 0 | 2 |
| $1/10$ | 37 | 2 | 0 | 2 |

The exact no-lift matches without domination are observed equalities, not
applications of R25. This run validates the monoid and one declared forced
split; it does not measure recursive grammar depth and does not enter the
cycle-facing hot-row domain. The detached run was `ia_cylinder_pair`. Exact
fields, domain, cap counts, CSV, checkpoint, log, and wrapper are in the
single [`working-data summary`](../../../../working_data/constrained_rho_families/ia_cylinder_pair_20260715.md).

## Entry 22: Ordered Christoffel Cross-Determinant Excursion

The GPT-theory agent response supplied on 2026-07-15, beginning “Yes. There is
a concrete algebraic route through the ordered Christoffel grammar,” answers
the request for a genuinely compressed recurrence without attempting to
compress the least representatives $R(W)$ and $H(W)$. Define

```math
A_W=3^{u(W)},
\qquad
B_W=2^{n(W)},
\qquad
D_W=B_W-A_W,
```

and

```math
\Omega(U,V)=D_V\rho_U-D_U\rho_V.
```

Direct verification corrects two signs in the supplied four-identity display.
With the repository's ordered definition of $\Omega$, the exact identities are

```math
\Omega(UV,V)=A_V\Omega(U,V),
\qquad
\Omega(U,UV)=B_U\Omega(U,V),
```

and

```math
\Omega(VU,U)=-A_U\Omega(U,V),
\qquad
\Omega(UV,U)=-B_U\Omega(U,V).
```

Thus an ordered neighboring Christoffel pair evolves from $\Omega=\pm1$ with
the compact state

```math
\Omega=\pm2^\alpha3^\beta,
```

where the two ordered grammar moves add $u_V$ to $\beta$ or $n_U$ to
$\alpha$. This is promoted as R28.

Under the R25 no-lift match, put

```math
N=H(U)=R(V),
\qquad
s=R(U)-N,
\qquad
t=N-H(V).
```

Then

```math
\Omega(U,V)=D_UB_Vt-D_VA_Us.
```

R29 proves the favorable-node certificate. If

```math
b=0,
\qquad
3^{u_U}>2^{n_V},
\qquad
u_U>u_V,
\qquad
\beta\ge u_U,
```

then reduction modulo $3^{u_U}$ and the size bound force $t=0$. Hence
$R(V)=H(V)$, making the Christoffel child $V$ an integer cycle word. In the
positive nontrivial least-period setting, that child is discharged by sign,
the imported Knight theorem, or least-period primitivity.

This is recorded as a bounded excursion along the current suffix path, not an
IA reorientation. Its single compute round is a metadata-only parse of forced
cap segments, recording node dimensions, $(\alpha,\beta)$, favorable-node
depth, directive prefixes, and failure classes, including the two tractable
$b=0$ cases from Entry 21. If relevant full parses lack favorable nodes or the
depth data do not support a plausible uniform grammar bound, the excursion
stops after that compact classification. No decision about a broader IA
direction is recorded at this stage.

## Entry 23: Favorable-Node Coverage Audit And Exact Incompatibility

The streaming probe `tools/probe_ia_christoffel_favorable_nodes.py` completed
the single metadata-only round specified in Entry 22. It evaluated all $101$
positive-denominator rows in `data/convergents_log2_3.csv` at each cap

```math
\alpha\in\left\{\frac14,\frac16,\frac18,\frac1{10}\right\}.
```

The $404$ row-cap cases produced $94{,}672$ oriented standard-pair grammar
nodes. The exact predicate census was

| predicate | nodes |
|---|---:|
| $3^{u_U}>2^{n_V}$ | 47,336 |
| $u_U>u_V$ | 47,336 |
| $v_3(\Omega)\ge u_U$ | 27,536 |
| modulus and odd-count domination | 47,336 |
| odd-count and valuation domination | 0 |
| all R29 favorable conditions | 0 |

No cap had an abstract favorable node, an exact dimension-aligned standard
pair, or an aligned favorable pair. The panel included all eight row-cap cases
corresponding to the prior tractable $b=0$ observations. The probe deliberately
did not infer factor alignment from dimensions, and assigned no R29
certificate.

The zero coverage has an exact explanation, promoted as R30. For the ordered
standard-pair trace based at $(1,10)$,

```math
\boxed{v_3(\Omega)=u(U_{\mathrm L})-1.}
```

The identity is invariant under both grammar moves. Taking
$U=U_{\mathrm L}$ misses valuation domination by one; taking
$U=U_{\mathrm R}$ can meet valuation domination only when $u_U<u_V$. Thus the
R29 valuation and odd-count conditions are incompatible on every neighboring
standard-pair node, independently of cap or row size.

The detached runs used session `ia_christoffel_nodes`. Exact case and node
records, cap counts, checkpoint, logs, and wrapper are in the single
[`working-data summary`](../../../../working_data/constrained_rho_families/ia_christoffel_favorable_nodes_20260715.md).
This completes the bounded neighboring-pair excursion. It does not decide a
broader IA reorientation and does not rule out a separately justified
intercept-aware factor theorem.

## Entry 24: Theory Review And One-Digit Boundary Residual

The GPT-theory-agent review supplied on 2026-07-15, beginning “Bottom line
Entries 20–23 complete a useful bounded excursion,” agrees with the exact
closure in Entry 23: the neighboring standard-pair route has no coverage for
structural reasons, rather than because the finite panel was too small.
R24–R25 remain useful cylinder infrastructure, R28 remains a useful ordered
determinant recurrence, and R30 is the theorem that closes this particular
certificate route.

The review's “miss by one” statement requires the standard orientation
$U=U_{\mathrm L}$; the reversed orientation has the incompatible odd-count
ordering described in R30. In that standard orientation, suppose $b=0$ and

```math
3^{u_U}>2^{n_V},
\qquad
u_U>u_V.
```

Then the R29 cross equation and R30 give the exact residual form

```math
R(V)-H(V)=c(U,V)3^{u_U-1},
\qquad
c(U,V)\in\{-2,-1,1,2\},
```

with

```math
c(U,V)\equiv 2^{-n_U-1}\pmod 3.
```

Thus $c(U,V)\in\{1,-2\}$ when $n_U$ is odd and
$c(U,V)\in\{2,-1\}$ when $n_U$ is even. This has been promoted as R31. It is
an exact one-ternary-digit confinement theorem, but it leaves both signs
available and therefore proves no no-lift or admissibility exclusion.

The bounded excursion stops here. No further neighboring-pair coverage census,
intercept-blind modular search, or ray recurrence is requested. R31 may be
tested later as a source term for a structured clearance or Green-response
obstruction only after a theorem supplies the required factor, phase, and
coverage interface. Existing Layer 2 material is therefore retained as an
optional proved-scope module, not presumed to solve this interface. No compute
was requested or launched for this entry.
