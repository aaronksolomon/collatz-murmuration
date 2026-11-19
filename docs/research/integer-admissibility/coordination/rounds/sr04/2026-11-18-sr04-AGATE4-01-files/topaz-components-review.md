# AGATE4 independent review — TOPAZ4 components and coordinated edits

Date: 2026-11-18, America/Los_Angeles.
Reviewer: `/root/independent_native_route`, internal analytical reviewer
for AGATE4; not a coauthor of TOPAZ4's mathematics.
Status: **ACCEPT T4-C–F and the coordinated-window consequence, with the
printed fixed-cut, source-interval and return guards.**
No mathematical correction is required.

Object: [TOPAZ4/01](../2026-11-18-sr04-TOPAZ4-01-work.md),
Git blob `e91ec8a5fe6f276d3c17d97456531d83d77cabd1`,
Entries 3–4 and 6 plus Checkpoint 3.
The full supplied source, earlier T4-A/B dependencies, and the linked
[independent review](../2026-11-18-sr04-TOPAZ4-01-files/independent-review.md)
were read. The latter was inspected at blob
`f847859881842c709c2175ef0652b95a4d13edcf`.
The materialized source has one extra terminal newline; deleting that newline
recovers the stated source blob exactly.

Scope: fixed-source proof audit and inspection of published evidence.
No new seed search, phase enumeration, trajectory replay or source mutation
was performed. The announced TOPAZ4 phase study remains its author's work.

## 1. Claim dispositions

| Claim | Disposition |
|---|---|
| T4-C symbolic normal form | Accept: the gap moduli form a divisibility chain; right reductions terminate and have a unique terminal word. Equal residue vectors characterize symbolic components. |
| Native no-wrap/source minimum | Accept: integral right moves preserve the actual endpoint; positivity excludes a nonpositive reduced source. Least representatives decrease inside one modulus. |
| Complete source-cap components | Accept for the full native interval at the fixed original cut. T4-A identifies all admitted edges; reduction and its reverse stay inside the cap. |
| Quality-restricted connectivity | Restrict exactly as the source does: invariants survive, but connectivity/source optimality cannot be transferred automatically to an arbitrary quality subgraph. |
| T4-D single-zero relocation | Accept: the ternary-unit obstruction forces nonzero carry; the exact size bound gives $a+d\ge243$ and $d\ge144$. |
| T4-E isolation family | Accept at the fixed cut: five initial ones block every allowed early odd slide; no 144-one run excludes both orientations of the complementary zero move. |
| T4-F common-suffix rigidity | Accept: an actual common suffix gives exact ternary divisibility; the actual endpoint interval forces equality and a synchronized merger. |
| Endpoint-changing coordinated-window gate | Accept with the stated returning source ranges. It counts odd inputs inside the entire changed window, not changed bits or individually moved odds. |

The source's global header and earlier pending/open-existence language are
historical and explicitly superseded by later checkpoints. They do not
invalidate the pinned mathematical delta.

## 2. Proof audit

### 2.1 Triangular gap invariants, confluence and source attainment

For odd index $i$, the right move subtracts a positive multiple of
$m_i=2\cdot3^i$ from $z_i$ and adds it to $z_{i-1}$.
The effect on the previous gap is a multiple of
$m_i=3m_{i-1}$. Therefore every residue $z_i\bmod m_i$ is invariant under
all forward and inverse allowed moves.

Each right move strictly increases the sum of the physical odd positions,
which is bounded for fixed length and weight. A terminal word has
$0\le z_i<m_i$, hence has the unique displayed residue gaps.
The total zero count fixes its initial gap.
A right-to-left reduction realizes this word. The same terminal word for
all terminating schedules proves confluence; reducing and reversing
connects exactly the equal-residue words.

The native strengthening pays an additional issue not supplied by symbolic
confluence alone. The right-move source difference is integral by the
divisibility condition. The final affine equation implies the entire
native cylinder over ordinary integers, including signed inputs.
Nonpositive integer inputs cannot reach a positive endpoint, so the reduced
source is positive. Starting from the least source below $2^n$, it remains
strictly below that modulus and cannot wrap. The common endpoint identity
and the source/root extrema are therefore attained inside the declared
symbolic class, rather than optimized over an unattained real relaxation.

For the cap $2<x<2^{100}<2^{485}$, each vertex is already its word's least
positive representative. T4-A forces every cap edge to be a divisible
endpoint-preserving move. Normalization decreases the source and retains
the actual endpoint above two; no intermediate source can enter the trivial
invariant set. Hence equal-residue cap vertices connect through the same
normal vertex inside the cap. Reversing those reductions also stays inside
the interval because every intermediate source is no larger than the
corresponding original vertex.

This justifies the complete component statement and the common fifth-odd-state
consequence: late odd positions and the actual endpoint are fixed, so
injectivity of the identical suffix fixes its entrance as well.

The seven-step 49/51 control correctly has two distinct normal residue
vectors with a common endpoint. Thus class completeness does not become
completeness for arbitrary endpoint fibers.

### 2.2 Complementary one-zero move and target isolation

The printed single-zero numerator difference is

```math
-2^j3^{u-a-d}(3^d-2^d).
```

Its last factor is odd and is a unit modulo three.
Subtraction therefore gives $v_2(\Delta x)=j\le99$, and the reduced carry
cannot vanish modulo three.
If $a+d\le242$, its absolute numerator is bounded by

```math
3^{242}(2^{100}+2^{99})
<2^{384}(2^{100}+2^{99})
=3\cdot2^{483}<2^{485},
```

contradicting the nonzero integral carry. The exact exponent comparison
$3^{242}<2^{384}$ follows from the already paid row inequality as stated.
Thus $a+d\ge243$ and $d\ge144$.
The ternary-unit argument also excludes equal selected endpoints.

For isolated-odd moves T4-A permits only ranks $0,1,2,3$.
Five initial ones leave no zero block immediately before or after any
of these four odd inputs. This blocks both directions.
A word with no 144-one run also blocks both orientations of the zero move.
T4-E therefore gives genuine isolation in the expanded single-symbol/run
graph, not just in its odd-slide subgraph.

### 2.3 Common-suffix rigidity and the coordinated-window count

For an actual common final suffix $S$ with $b$ odd inputs, affine subtraction
gives

```math
2^{|S|}(y'-y)=3^b(v'-v).
```

Ordinary integrality implies $3^b\mid y'-y$. An endpoint interval of diameter
strictly less than $3^b$ forces $y'=y$; suffix injectivity then forces
$v'=v$ at the same shortcut time.

With $2<x,x'<2^{100}$ and $0<E<x$, $0<E'<x'$, the actual endpoints both
lie in $(0,2^{101})$. The source's exact factorization
$3^{12}>2^{19}$ and $3^4>2^6$ proves $3^{64}>2^{101}$.
Thus 64 common suffix odd sources force an actual merger.

The general-initial-clock extension of
[SR03-EDIT1](../../../../direct-exclusion/actual-orbit-packing/results/SR03-native-edit-results.md#sr03-edit1)
was separately read at its canonical blob
`c613a22b2bf392c40462bf8cc2d41c2846bac667`.
Equal full signatures and a synchronized common suffix do supply the
relevant matched odd-clock premise for a distinct pair.
The additional signed-mass and error gates remain separate; T4-F does not
supply them or create the second native path.

For distinct selected endpoints, the common suffix has at most 63 odd inputs.
The first parity disagreement is exactly at $j=v_2(x'-x)\le99$.
Thus its common prefix odd count is $a\le99$.
The equal signature makes the intervening changed-window count the same
on both paths, namely

```math
v=306-a-b\ge243-a\ge144.
```

The longest common prefix and suffix cannot overlap for distinct words;
their changed window is well-defined. The bound applies to that entire
window and permits sparse changes far apart. It is not an additive
per-swap cost, a bound on the number of changed bits, or a classification
of all same-endpoint mergers.

## 3. Evidence inspected and original-cut consequences

The existing two-target receipt
[peer-verification.json](../2026-11-18-sr04-TOPAZ4-01-files/peer-verification.json)
was inspected at blob
`fc9b7b4fbf444a03bae4057c271c51576099c2e3`.
It records two native replays, 970 checked steps, the exact full target
predicates, normality, zero initial gaps and singleton residue classes.

The existing
[run-length-check.json](../2026-11-18-sr04-TOPAZ4-01-files/run-length-check.json)
was inspected at blob
`d6485321786d7d48652d819f3fd334eafdded988`.
It records maximum odd-run lengths 63 and 94 for AGATE4 W1 and ONYX4 W1.
This reviewer inspected the receipts but did not rerun these calculations.

The original cuts of **both AGATE4 W1 and ONYX4 W1 may now be adopted as
isolated** in the source-capped graph generated by moving one symbol through
a contiguous run of the other symbol. The previously conditional statement
in AGATE4 §10.2 no longer needs to remain unreviewed.
The stronger T4-D/E consequence excludes single-zero moves as well as
isolated-odd moves.

This does not mean that the paths are isolated under phase changes,
arbitrary coordinated edits, a different move alphabet, or intermediate
sources outside the cap. It establishes no rarity or source-density claim.

AGATE4 §10's actual $100U/001U$ pair is therefore consistent with the
accepted isolation result: it occurs at the three-step backward phase and
uses a different selected endpoint. It does not connect the original W1
vertex to another vertex inside the original fixed-cut graph.

## 4. Five-phase predictions: distinguish derivation from replay

TOPAZ4 Checkpoint 3 announces a study of the five supplied phases but does
not yet publish its phase-component result at the reviewed source blob.
The following records the consistency of the lead's existing prediction
with T4-C. It is **not a claim that TOPAZ4 has already authored or replayed
this table**, and no duplicate phase computation was run.

Write the saved W1 word as $W=U100=1R$, with $U$ of length 482.
The lead's already-attained phases have words as follows.

| Relative phase | Word | Component consequence predicted by T4-C |
|---|---|---|
| $-3$ | $100U$ | Exactly two odd-slide vertices: this source $p=(8x-1)/3$ and the normal $001U$ source $p-1$. This actual pair is already independently verified in AGATE4 §10. |
| $-2$ | $00U1$ | Normal word with two initial zeros. Its inverse first-odd move predicts exactly one partner, at $4x+1$, with endpoint $4y$, merging at synchronized step three onto $T(x)$. This is a derived prediction awaiting the author's announced fixed-object study. |
| $-1$ | $0U10$ | Normal word with one initial zero; no modulus multiple can be added while keeping the zero budget, predicting a singleton. |
| $0$ | $U100$ | Normal word with no initial zeros; the singleton is already in TOPAZ4's inspected receipt. |
| $1$ | $R1$ | Normal word with no initial zeros, predicting a singleton. |

The symbolic reason is short. The original long initial odd run keeps the
early post-odd gaps zero except the displayed two-zero gap in $100U$.
At later ranks the modulus exceeds the total zero budget.
For a normal residue vector the possible nonnegative additions are
$z_i=r_i+m_i k_i$, and their total cannot exceed its initial gap.
An initial gap zero or one permits no nonzero $k_i$.
An initial gap two permits only $k_0=1$ in addition to the normal word.

The affected words cannot acquire a 144-one run merely by these displayed
local changes: the inherited maximum is 63 and at most one additional one
joins a run. Thus T4-D is consistent with the same component sizes in the
expanded single-symbol/run graph.

Keep this prediction separate from the already reviewed original-cut
isolation and the already verified $p,p-1$ pair. The ongoing TOPAZ4 phase
study owns its concrete source/endpoint/root/quality instantiations.
No general quality-subgraph connectivity theorem is inferred from the table.

## 5. Scientific consequence and adoption wording

**Retain and use.** T4-C completes a declared local edit system rather than
a universal shape theory: confluence, a unique normal source without wrapping,
and exact source-cap components. T4-D/E give nonvacuous isolation of two
actual high-quality target vertices. T4-F and the span consequence extend
the finite arithmetic consumer to arbitrary equal-signature native words
under actual return conditioning, while retaining a genuine merger alternative.

No external novelty claim is independently established here.
OSI-C1 and native-cylinder arithmetic remain the inherited algebraic resources.
The useful new consequences concern the precisely stated edit graph and
the actual finite endpoint interval.

Suggested lead uptake:

> Accept TOPAZ4/01 T4-C–F and its coordinated-window consequence at blob
> `e91ec8a5fe6f276d3c17d97456531d83d77cabd1`, with independent proof
> audit and inspection of the published fixed-target receipts. The original
> AGATE4 W1 and ONYX4 W1 cuts are isolated in the small-source single-symbol/run
> graph; AGATE4 §10.2's earlier isolation dependency is now reviewed. The
> admitted phase merger remains an exact demonstration of cut dependence.
> Adopt the normal form and complete components only for the declared
> source-capped odd-slide graph, not arbitrary endpoint fibers or arbitrary
> quality-restricted subgraphs. Adopt the 144-odd changed-window gate only
> for the specified already-native returning pair with distinct selected
> endpoints. The five-phase component classification is a compatible
> derived prediction, separate from the source's announced and not-yet-read
> phase study.

No edit to AGATE4's main work, the plateau review or any peer file was made.

