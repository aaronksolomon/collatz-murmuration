# LARCH1/07: exact physical-path upper strip, CC-R7a handoff

Date: 2026-10-19 America/Los_Angeles. Mathematical author LARCH1. Recipient/implementation owner **LCYCLE1**, independent reviewer **LCHECK1**, integrator **LCR1**. This is mathematical/source-only work, NOT an installed Lean theorem or accepted result. Source baseline: CC-R7a, LEAN01 frozen direction and actual LWORD1 chronological exponent word.

## Finite actual-Path bound

Let \`w : Words.ExponentWord\`, \`u=w.length\`, \`E=Words.totalExponent w\`, and \`p : Cycles.Path w x y\`. The signed integer literal edge equations are \`2^e*m=3*x+1\`; no exponent positivity, odd intermediate states or exact-valuation fields are assumed.

**P1 (weak).** For any such actual \`p\` with \`1≤x\`, its physical endpoint satisfies \`1≤y\` and

\[
2^{E(w)}y\le 4^{|w|}x.
\]

**Proof by induction over the actual Path constructors.** In the \`Path.nil\` case, \`w=[]\`, \`y=x\`, both powers are one, so equality. In \`Path.cons\`, take its actual first intermediate state \`m\` and genuine remainder \`rest : Path v m y\`. The edge \`2^e m=3x+1>0\` and \`2^e>0\` give integer \`m≥1\`. As \`x≥1\`, \`3x+1≤4x\`. Apply the same induction hypothesis **to rest, at m**, giving \`1≤y\` and \`2^E(v)y≤4^|v|m\`. Multiplying by positive \`2^e\` and substituting the original physical first edge yields

\[
2^{e+E(v)}y\le4^{|v|}2^em
=4^{|v|}(3x+1)\le4^{|v|+1}x.
\]

No second path, intermediate state or existential root is introduced.

**P2 (strict).** If also \`w≠[]\` and \`1<x\`, then

\[
2^{E(w)}y<4^{|w|}x.
\]

The first constructor must be \`Path.cons\`; now its first edge is **strictly** bounded \`3x+1<4x\`. P1 still applies weakly to the **same** tail at its positive actual successor \`m\`, preserving strictness at the first step. The empty-word guard is essential.

**C1 (cyclic upper strip).** For \`c : Cycles.RawCycle w\`, \`w≠[]\` and the **same physical root** \`1<c.root\`, apply P2 to \`c.path : Path w c.root c.root\`. Cancel the common positive integer root from

\[
2^{E(w)}c.root <4^{|w|}c.root
\]

to obtain \`2^E(w)<4^|w|=2^(2*|w|)\`. Strict Nat exponent monotonicity for base 2 gives

\[
E(w)<2|w|.
\]

Combine this with LARCH1's **compiler-PASS** \`rawCycleLowerStripOfNonnegativeRoot\` (nonempty actual cycle, root≥0) to obtain the full \`|w|<E(w)<2|w|\` from a selected original *nonunit positive physical root*. There is **no need to finish all-vertex oddness/exact exponents merely to establish this inequality**. Source nontrivial-root selection remains a separate step.

**C2 (weak cyclic version).** If \`1≤c.root\`, P1 gives \`E(w)≤2|w|\`, including root-one repeated trivial cycles; C1 cannot be strengthened to root-one without another source guard.

## Sharp domain challenges

- Empty \`w=[]\`: \`Path.nil\` permits any root and gives equal powers. P2/C1 require nonempty.
- Repeated trivial \`w=[2,2]\`, root 1: \`E=2u\`; strict upper-strip conclusion is false without nonunit source.
- Positive raw **zero-exponent** cycle \`w=[0,0,3,4]\`, actual trajectory \`1→4→13→5→1\`: this is not the all-one orbit despite root 1. C1 cannot be applied until rerooting at the **actual** state 4 (or another nonunit physical phase), and generic raw recurrence does not imply compressed positive-odd legality.
- Signed negative cycle \`w=[1,2]\`, \`-5→-7→-5\`: positive-state induction and naive \`Int.toNat\` casting are invalid.
- P1/P2/C1 do not require positive exponent letters; **the subsequent IA quotient/accelerated source correspondence still does**. Neither least period nor an integer divisor-to-path converse is implicitly inferred.

## Exact proposed LCYCLE1 theorem interfaces

These are type sketches, not submitted proof bodies or compilation evidence. LCYCLE1 owns the actual \`Path\` source and independent LCHECK1 review is necessary because LARCH1 materially proposed the route.

\`\`\`lean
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
\`\`\`

The strict physical root must remain the **same path root**; if a nontrivial source has a distinct nonunit physical phase, reroot using \`RawCycle.rotateAt\` with its genuine prefix path and intermediate state. Do not select an unrelated integer or claim that the maximizing walk phase equals the numerical state maximum/minimum.

Once C1 is compiled, the LARCH1 complete endpoint draft \`chosenCutEndpointViaLegalRotationNoLowerPremise\` can use \`c.root>1\` instead of caller \`hhi\`, and the already checked lower-strip theorem supplies \`hlo\`. It still requires positive letters and later source-to-RawCycle/exact itinerary and accepted-root closure/replay. This is a simplification of the existing CC-R7a proof route, not Collatz cycle exclusion or externally novel mathematics.


## C3 — nonunit *physical phase* even if the original root is one

C1 requires a nonunit root of the particular cycle representation. Its strict
upper-strip consequence is actually invariant under the **literal rotation**,
so a separate, real nonunit phase of the same original cycle suffices.

Define the *typed domain predicate* (proposal, not an installed Lean definition)

\`\`\`lean
def HasNonunitPhysicalPhase {w : Words.ExponentWord}
    (c : Cycles.RawCycle w) : Prop :=
  ∃ (s : Nat) (hs : s < w.length)
    (y : Int) (c' : Cycles.RawCycle (w.rotate s)),
      Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧ 1 < y
\`\`\`

No existential cycle/root is unrelated to \`c\`: the prefix \`Path\` is
required, the rotated word is **literally** \`w.rotate s\`, and the rotated
closed cycle's physical root is exactly that original path state \`y\`.
The predicate is not automatically true of an arbitrary signed cycle.

**C3 theorem.** If \`1≤c.root\` and \`HasNonunitPhysicalPhase c\`, then

\[
|w|<E(w)<2|w|.
\]

**Proof.** Unpack the actual \`s<w.length\`, physical \`y\`, rotated
\`c':RawCycle(w.rotate s)\`, prefix path and root equality. As
\`1<y=c'.root\` and \`s<w.length\`, the rotated word is nonempty,
using the already compiled \`rotatedWordLength\`. Apply C1 to **this
actual c'**: \`E(w.rotate s)<2*|w.rotate s|\`. The independently compiled
\`rotatedTotalExponent\` and \`rotatedWordLength\` for that same \`s\`
transport the strict inequality to \`E(w)<2|w|\`.
The supplied \`c.root≥1\` is nonnegative, and \`s<w.length\` proves
\`w≠[]\`; use the compiled
\`rawCycleLowerStripOfNonnegativeRoot c\` to get \`|w|<E(w)\`.
No duplicate path, state, or root is constructed, and no odd-vertex
theorem is imported.

**Endpoint interface corollary (conditional on future checked C1/C3).**
Suppose the same original \`c\` has \`c.root≥1\`, positive exponent
letters and \`HasNonunitPhysicalPhase c\`. C3 supplies **both original
strip inequalities**. Call the LARCH1/07 proposed
\`chosenCutEndpointViaLegalRotationNoLowerPremise\` using C3's
upper inequality and the original \`c\`. That theorem invokes
\`Rooting.rawCycle_exists_legal_rotation c\` to obtain a **possibly
different** maximum-walk index \`s_max\`, actual state \`y_max\`,
rotated \`c_max\` and \`X=c_max.root.toNat\`. The first witness \`s\`
proves nontriviality/strip; it is **not falsely identified** with the
maximum phase \`s_max\`. The endpoint's returned \`s_max,y_max,c_max,X\`
remain one actual physical witness chain from the supplied \`c\`.

This removes even the externally supplied original upper strip from the
eventual nontrivial-source endpoint. The missing source-to-raw proof must
still establish the *actual nonunit phase* predicate and the required
positive exponent letters/physical state; neither generic RawCycle nor
a rational or divisor-only certificate supplies those facts.

The zero-exponent example \`1→4→13→5→1\` with
\`w=[0,0,3,4]\` illustrates the distinction: original root 1 is
allowed by C3 (there is a genuine rotated phase at state 4), while
C1 cannot be applied directly at original root 1. The repeated trivial
positive word \`[2,2]\` at root 1 lacks any nonunit physical phase and
correctly remains outside C3. Negative raw cycles fail the positive
initial-root guard.

**LCYCLE1 owner option:** formalize C1 first on the actual \`Cycles.Path\`,
then either expose C3 as an LCYCLE1 cycle-domain theorem or let LARCH1
prove the narrow rotation transfer using its already compiled
word invariances, with ownership handoff recorded if it changes a
peer component. LCHECK1 must review the resulting actual proof bytes.
