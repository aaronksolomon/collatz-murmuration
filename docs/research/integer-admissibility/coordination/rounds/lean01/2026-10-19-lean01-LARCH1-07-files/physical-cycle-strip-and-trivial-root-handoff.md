# LARCH1/07 consolidated physical-cycle strip and root-one classification

**Formatting-only peer-facing reexport, 2026-10-19.** Original source-level
proof entries remain preserved in the two separately published files; this
copy replaces unintentionally escaped Markdown backticks for readable inline
code and Lean fences. It changes no mathematical claims, hypotheses, typed
witness conditions, theorem signatures, review status or compiler evidence.
Both parts are still author-side mathematical proposals requiring LCYCLE1
implementation and uninvolved LCHECK1 review.

---
# LARCH1/07: exact physical-path upper strip, CC-R7a handoff

Date: 2026-10-19 America/Los_Angeles. Mathematical author LARCH1. Recipient/implementation owner **LCYCLE1**, independent reviewer **LCHECK1**, integrator **LCR1**. This is mathematical/source-only work, NOT an installed Lean theorem or accepted result. Source baseline: CC-R7a, LEAN01 frozen direction and actual LWORD1 chronological exponent word.

## Finite actual-Path bound

Let `w : Words.ExponentWord`, `u=w.length`, `E=Words.totalExponent w`, and `p : Cycles.Path w x y`. The signed integer literal edge equations are `2^e*m=3*x+1`; no exponent positivity, odd intermediate states or exact-valuation fields are assumed.

**P1 (weak).** For any such actual `p` with `1≤x`, its physical endpoint satisfies `1≤y` and

\[
2^{E(w)}y\le 4^{|w|}x.
\]

**Proof by induction over the actual Path constructors.** In the `Path.nil` case, `w=[]`, `y=x`, both powers are one, so equality. In `Path.cons`, take its actual first intermediate state `m` and genuine remainder `rest : Path v m y`. The edge `2^e m=3x+1>0` and `2^e>0` give integer `m≥1`. As `x≥1`, `3x+1≤4x`. Apply the same induction hypothesis **to rest, at m**, giving `1≤y` and `2^E(v)y≤4^|v|m`. Multiplying by positive `2^e` and substituting the original physical first edge yields

\[
2^{e+E(v)}y\le4^{|v|}2^em
=4^{|v|}(3x+1)\le4^{|v|+1}x.
\]

No second path, intermediate state or existential root is introduced.

**P2 (strict).** If also `w≠[]` and `1<x`, then

\[
2^{E(w)}y<4^{|w|}x.
\]

The first constructor must be `Path.cons`; now its first edge is **strictly** bounded `3x+1<4x`. P1 still applies weakly to the **same** tail at its positive actual successor `m`, preserving strictness at the first step. The empty-word guard is essential.

**C1 (cyclic upper strip).** For `c : Cycles.RawCycle w`, `w≠[]` and the **same physical root** `1<c.root`, apply P2 to `c.path : Path w c.root c.root`. Cancel the common positive integer root from

\[
2^{E(w)}c.root <4^{|w|}c.root
\]

to obtain `2^E(w)<4^|w|=2^(2*|w|)`. Strict Nat exponent monotonicity for base 2 gives

\[
E(w)<2|w|.
\]

Combine this with LARCH1's **compiler-PASS** `rawCycleLowerStripOfNonnegativeRoot` (nonempty actual cycle, root≥0) to obtain the full `|w|<E(w)<2|w|` from a selected original *nonunit positive physical root*. There is **no need to finish all-vertex oddness/exact exponents merely to establish this inequality**. Source nontrivial-root selection remains a separate step.

**C2 (weak cyclic version).** If `1≤c.root`, P1 gives `E(w)≤2|w|`, including root-one repeated trivial cycles; C1 cannot be strengthened to root-one without another source guard.

## Sharp domain challenges

- Empty `w=[]`: `Path.nil` permits any root and gives equal powers. P2/C1 require nonempty.
- Repeated trivial `w=[2,2]`, root 1: `E=2u`; strict upper-strip conclusion is false without nonunit source.
- Positive raw **zero-exponent** cycle `w=[0,0,3,4]`, actual trajectory `1→4→13→5→1`: this is not the all-one orbit despite root 1. C1 cannot be applied until rerooting at the **actual** state 4 (or another nonunit physical phase), and generic raw recurrence does not imply compressed positive-odd legality.
- Signed negative cycle `w=[1,2]`, `-5→-7→-5`: positive-state induction and naive `Int.toNat` casting are invalid.
- P1/P2/C1 do not require positive exponent letters; **the subsequent IA quotient/accelerated source correspondence still does**. Neither least period nor an integer divisor-to-path converse is implicitly inferred.

## Exact proposed LCYCLE1 theorem interfaces

These are type sketches, not submitted proof bodies or compilation evidence. LCYCLE1 owns the actual `Path` source and independent LCHECK1 review is necessary because LARCH1 materially proposed the route.

```lean
theorem Path.positive_upper_bound {w : Words.ExponentWord}
    {x y : Int} (p : Path w x y) (hx : 1 ≤ x) :
    1 ≤ y ∧
      (2 : Int) ^ Words.totalExponent w * y ≤ (4 : Int) ^ w.length * x

theorem Path.strict_upper_bound_of_nonunit {w : Words.ExponentWord}
    {x y : Int} (p : Path w x y) (hw : w ≠ []) (hx : 1 < x) :
    (2 : Int) ^ Words.totalExponent w * y < (4 : Int) ^ w.length * x

theorem RawCycle.upper_strip_of_nonunit_root {w : Words.ExponentWord}
    (c : RawCycle w) (hw : w ≠ []) (hx : 1 < c.root) :
    Words.totalExponent w < 2 * w.length
```

The strict physical root must remain the **same path root**; if a nontrivial source has a distinct nonunit physical phase, reroot using `RawCycle.rotateAt` with its genuine prefix path and intermediate state. Do not select an unrelated integer or claim that the maximizing walk phase equals the numerical state maximum/minimum.

Once C1 is compiled, the LARCH1 complete endpoint draft `chosenCutEndpointViaLegalRotationNoLowerPremise` can use `c.root>1` instead of caller `hhi`, and the already checked lower-strip theorem supplies `hlo`. It still requires positive letters and later source-to-RawCycle/exact itinerary and accepted-root closure/replay. This is a simplification of the existing CC-R7a proof route, not Collatz cycle exclusion or externally novel mathematics.


## C3 — nonunit *physical phase* even if the original root is one

C1 requires a nonunit root of the particular cycle representation. Its strict
upper-strip consequence is actually invariant under the **literal rotation**,
so a separate, real nonunit phase of the same original cycle suffices.

Define the *typed domain predicate* (proposal, not an installed Lean definition)

```lean
def HasNonunitPhysicalPhase {w : Words.ExponentWord}
    (c : Cycles.RawCycle w) : Prop :=
  ∃ (s : Nat) (hs : s < w.length)
    (y : Int) (c' : Cycles.RawCycle (w.rotate s)),
      Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧ 1 < y
```

No existential cycle/root is unrelated to `c`: the prefix `Path` is
required, the rotated word is **literally** `w.rotate s`, and the rotated
closed cycle's physical root is exactly that original path state `y`.
The predicate is not automatically true of an arbitrary signed cycle.

**C3 theorem.** If `1≤c.root` and `HasNonunitPhysicalPhase c`, then

\[
|w|<E(w)<2|w|.
\]

**Proof.** Unpack the actual `s<w.length`, physical `y`, rotated
`c':RawCycle(w.rotate s)`, prefix path and root equality. As
`1<y=c'.root` and `s<w.length`, the rotated word is nonempty,
using the already compiled `rotatedWordLength`. Apply C1 to **this
actual c'**: `E(w.rotate s)<2*|w.rotate s|`. The independently compiled
`rotatedTotalExponent` and `rotatedWordLength` for that same `s`
transport the strict inequality to `E(w)<2|w|`.
The supplied `c.root≥1` is nonnegative, and `s<w.length` proves
`w≠[]`; use the compiled
`rawCycleLowerStripOfNonnegativeRoot c` to get `|w|<E(w)`.
No duplicate path, state, or root is constructed, and no odd-vertex
theorem is imported.

**Endpoint interface corollary (conditional on future checked C1/C3).**
Suppose the same original `c` has `c.root≥1`, positive exponent
letters and `HasNonunitPhysicalPhase c`. C3 supplies **both original
strip inequalities**. Call the LARCH1/07 proposed
`chosenCutEndpointViaLegalRotationNoLowerPremise` using C3's
upper inequality and the original `c`. That theorem invokes
`Rooting.rawCycle_exists_legal_rotation c` to obtain a **possibly
different** maximum-walk index `s_max`, actual state `y_max`,
rotated `c_max` and `X=c_max.root.toNat`. The first witness `s`
proves nontriviality/strip; it is **not falsely identified** with the
maximum phase `s_max`. The endpoint's returned `s_max,y_max,c_max,X`
remain one actual physical witness chain from the supplied `c`.

This removes even the externally supplied original upper strip from the
eventual nontrivial-source endpoint. The missing source-to-raw proof must
still establish the *actual nonunit phase* predicate and the required
positive exponent letters/physical state; neither generic RawCycle nor
a rational or divisor-only certificate supplies those facts.

The zero-exponent example `1→4→13→5→1` with
`w=[0,0,3,4]` illustrates the distinction: original root 1 is
allowed by C3 (there is a genuine rotated phase at state 4), while
C1 cannot be applied directly at original root 1. The repeated trivial
positive word `[2,2]` at root 1 lacks any nonunit physical phase and
correctly remains outside C3. Negative raw cycles fail the positive
initial-root guard.

**LCYCLE1 owner option:** formalize C1 first on the actual `Cycles.Path`,
then either expose C3 as an LCYCLE1 cycle-domain theorem or let LARCH1
prove the narrow rotation transfer using its already compiled
word invariances, with ownership handoff recorded if it changes a
peer component. LCHECK1 must review the resulting actual proof bytes.


---

# LEAN01 LARCH1/07 — classify root-one positive-exponent raw paths

Date: 2026-10-19 America/Los_Angeles. Mathematical author: LARCH1; proposed implementation owner: LCYCLE1; independent semantic reviewer: LCHECK1; integrator: LCR1. Frozen CC-R7a/LEAN01 context. This is **source-level mathematics**, not Lean compilation, accepted code, an axiom or a new cycle-exclusion result. No LCYCLE1-owned code is edited.

## Actual carrier and essential hypothesis

Let `p : CollatzCandidates.Cycles.Path w (1:Int) y`, where `w : Words.ExponentWord` is a literal finite chronological `List Nat`, and suppose every exponent **is at least one**:

\[
\forall e\in w,\quad e\ge1.
\]

The actual first step of `Path.cons` is `2^e m=3x+1`; the tail must be the actual original `Path v m y`. Crucially, there is no implicit oddness, exact-valuation, least-period or profile-legality constructor field.

### Lemma T0 — integer first step from 1

For `e≥1` and signed integer `m`, the equation `2^e m=4` has **exactly** these possibilities:

\[
(e,m)=(1,2)\quad\text{or}\quad(e,m)=(2,1).
\]

**Proof.** Since the RHS is strictly positive and the coefficient `2^e` is positive, the integer `m≥1`. If `e≥3`, then `2^e m≥8>4`, impossible. With `e=1` the equation is `2m=4` so `m=2`; with `e=2`, `4m=4` so `m=1`. The strictly-positive-letter premise excludes `e=0`, for which 1→4 would be possible.

### Lemma T1 — an even state 2 cannot have another positive-exponent step

There is **no** `Path (f :: v) (2:Int) z` with `f≥1`.
Its actual first edge would be `2^f m=3·2+1=7`, an even integer equal to an odd integer, impossible. No positivity of `m` is needed.

### Lemma T2 — complete finite path classification

For `p : Path w (1:Int) y` whose every exponent is positive, there is some `k : Nat` such that exactly one of these forms holds:

\[
\begin{aligned}
&w=[\underbrace{2,\dots,2}_{k}],\quad y=1,\\
&\text{or}\qquad w=[\underbrace{2,\dots,2}_{k},1],\quad y=2.
\end{aligned}
\]

The source list is literal `List.replicate k 2`, and the second case is its literal append with `[1]`.

**Proof by structural induction on the original Path proof.** For `Path.nil`, the word is empty, `y=1` and the first alternative holds with `k=0`. For `Path.cons e first rest`, the first physical source is 1. Lemma T0 gives either `e=2,m=1` or `e=1,m=2`.

In the former case apply the induction hypothesis **to this very tail** `rest : Path v 1 y`, preserving its positive-letter condition, and prepend a literal exponent 2 to either outcome. In the latter case Lemma T1 makes every nonempty `v` impossible, so the actual tail is `Path.nil 2`, `y=2` and `w=[1]` (the second alternative at `k=0`). The two alternatives have distinct `y` and are therefore disjoint.

This proof classifies *all* positive-letter paths beginning at 1, including an open path ending at 2, and requires no independently reconstructed predecessor path.

### Corollary T3 — root-one closed path is exactly the repeated trivial orbit

If `c : Cycles.RawCycle w` has `c.root=1`, positive letters and is closed at its own physical root, then T2 excludes its second alternative `y=2`. Therefore

\[
w=\mathrm{List.replicate}(w.length,2).
\]

In fact every physical intermediate state along `c.path` is 1: the literal first-edge equation from source 1 with exponent 2 has only successor 1, and the same reasoning repeats on the actual tail. This includes repeated words `[2,2]`, `[2,2,2]`; it does **not** claim their least period equals their word length. The length-zero raw cycle also has `w=[]`, and `c.root=1` is allowed; nonempty guards belong to strict strip theorems.

### Corollary T4 — a nonunit actual phase forces the original physical root above 1

Suppose `c.root≥1`, all letters are positive, and there is a **real** nonunit phase:

```lean
∃ (s : Nat) (hs : s < w.length) (y : Int)
  (c' : Cycles.RawCycle (w.rotate s)),
  Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧ 1 < y
```

Then **`1<c.root`**. If instead `c.root=1`, T3 gives `w` consisting only of literal exponent-2 steps. The supplied physical prefix `Path (w.take s) 1 y` is itself a path of exponent-2 steps and must end at 1 (by the actual edge equations), contradicting `1<y`. No unproved equality between an independent prefix end and `RawCycle.rotateAt`'s witness is needed; the stated nonunit-phase predicate already includes the literal prefix path and physical `c'.root=y`.

**Consequence for strict strip:** T4 plus LARCH1/07's *actual-path strict upper bound* C1 gives `E(w)<2*|w|` **at the original c.root**, with no need to reroot merely for the inequality. The separately compiled `rawCycleLowerStripOfNonnegativeRoot` gives `|w|<E(w)`. This avoids formalizing the all-phase odd/exact itinerary before establishing the source nontrivial strip. The end-to-end physical maximum-cut theorem can then use the original same c, not a substituted existential cycle.

The source-to-raw implication “nontrivial positive cycle ⇒ a physical nonunit phase” and exact positive-odd itinerary remain additional obligations. T4 does not deduce source nontriviality from word length, raw divisibility, or a rational periodic orbit.

## Adversarial boundary

- The literal signed-positive raw example `w=[0,0,3,4]`, `1→4→13→5→1`, is a **counterexample if exponent positivity is omitted**. Its first edge has exponent zero, so T0, T2, T3 and T4 correctly do not apply.
- `w=[2,2]`, root 1: all positive letters, but every physical state equals 1. This is a repeated trivial orbit; its length 2 does not make it nontrivial.
- Negative raw `[1,2]`, `-5→-7→-5`, does not satisfy root≥1 and must not be converted to a natural root by truncation.
- Open path `w=[2,2,1]`, `1→1→1→2`, is a genuine T2 **second** case; closedness is needed to eliminate it.
- Empty positive-letter word vacuously satisfies the predicate, but the strict-upper theorem still requires a nonempty actual cycle. T2's first case covers it correctly.

## Suggested precise theorem contracts for LCYCLE1 (not implemented)

```lean
theorem Path.one_source_positive_letters_classification
    {w : Words.ExponentWord} {y : Int}
    (p : Path w 1 y)
    (hpos : ∀ e, e ∈ w → 1 ≤ e) :
    ∃ k : Nat,
      (w = List.replicate k 2 ∧ y = 1) ∨
      (w = List.replicate k 2 ++ [1] ∧ y = 2)

theorem RawCycle.root_one_is_repeated_trivial
    {w : Words.ExponentWord} (c : RawCycle w)
    (hroot : c.root = 1)
    (hpos : ∀ e, e ∈ w → 1 ≤ e) :
    w = List.replicate w.length 2
```

T4 can then be a source-bridge theorem consuming a literal nonunit phase at
the same `c`, or an LARCH1 consumer after an explicitly reviewed LCYCLE1
T3 implementation. Its exact source/word/cycle/phase witnesses must be
preserved. This proposal is supplied for **LCYCLE1** to choose proof
organization, not as an authorized peer code edit. **LCHECK1** must review
the actual eventual theorem statements and proof bytes independently
because LARCH1 materially developed this route.

## Relation to current published work

Compared with the LARCH1/06 path bound and LARCH1/07 C1/C3 proof, T0–T4
supply an *orthogonal finite arithmetic route* to the essential
source-nontriviality guard. C3 used a **second actual nonunit physical
rotation** to prove the upper strip. T4 can instead show **the original
physical c.root is nonunit** under positive-letter conditions, allowing
the strict upper-strip bound and the later Rooting maximum-cut consumer
to act on the same original `c`. This is source-derived conditional
strengthening, not an exclusion theorem or external novelty claim.

---

## T5 — exact nontrivial word guard for a positive-root raw cycle

Assume a **nonempty** actual `c : Cycles.RawCycle w`, its supplied
physical integer root satisfies `1 ≤ c.root`, and every exponent letter
is strictly positive. Then the source-level P2/C1 and T3 proofs imply

\[
\boxed{\quad 1<c.root\quad\Longleftrightarrow\quad
w\ne\operatorname{List.replicate}(|w|,2).\quad}
\]

**Right-to-left:** If `c.root = 1`, T3 proves that the actual closed
path's entire exponent word is literally `List.replicate w.length 2`.
Thus `w` not equal to that list and `c.root ≥ 1` force `c.root > 1`.

**Left-to-right:** If `c.root > 1`, P2/C1 applies to the same nonempty
actual closed path and gives `E(w) < 2*|w|`. For
`w = List.replicate w.length 2`, elementary sum induction yields
`E(w) = 2*|w|`, contradicting the strict inequality. This direction
does not even require the positive-letter premise; it uses the actual
positive nonunit state, not a divisor-only cycle representation.

All guards are essential: empty `w` permits root 2 but is the length-0
replicate of 2; `[0,0,3,4]` permits root 1 and a non-all-2 word when
letter positivity is absent; negative-root cycles are outside the
positive-root condition. The repeated trivial word `[2,2]` at root 1
has both sides false, regardless of its displayed word length versus
least period. No 'nontrivial means length > 1' shortcut appears.

**Endpoint consequence (future, conditional until Lean checks):** After
LCYCLE1 proves P1/P2/C1 and T2/T3, the same-root physical chosen-cut
Endpoint consumer needs only the original literal
`RawCycle w`, `w ≠ []`, `1 ≤ c.root`, positive original letters and
`w ≠ List.replicate w.length 2` to derive the full strict source strip.
The lower strip is already compiler-PASS in LARCH1/06; the upper strip
follows from T5 and P2/C1. The compiler-unchecked
`chosenCutEndpointViaLegalRotationNoLowerPremise` then supplies its own
actual maximizing split `s`, original chronological prefix state `y`,
rotated `c'`, `X = c'.root.toNat`, and the legal height/reduced endpoint.
Neither the nonunit-root test nor the selected cut creates a second
independent cycle or changes a source exponent word.

Proposed signature for independent LCYCLE1 formalization (source-only):

```lean
theorem RawCycle.nonunit_root_iff_not_all_two
    {w : Words.ExponentWord} (c : RawCycle w)
    (hw : w ≠ []) (hroot : 1 ≤ c.root)
    (hletters : ∀ e, e ∈ w → 1 ≤ e) :
    1 < c.root ↔ w ≠ List.replicate w.length 2
```

This is a formal interface for an already scoped CC-R7a/trivial-orbit
fact, not an accepted Lean proof or a new exclusion theorem. LCYCLE1
retains ownership of the raw Path code; LCHECK1 must independently
review the eventual implementation because LARCH1 supplied the route.
