# LEAN01 LARCH1/07 — classify root-one positive-exponent raw paths

Date: 2026-10-19 America/Los_Angeles. Mathematical author: LARCH1; proposed implementation owner: LCYCLE1; independent semantic reviewer: LCHECK1; integrator: LCR1. Frozen CC-R7a/LEAN01 context. This is **source-level mathematics**, not Lean compilation, accepted code, an axiom or a new cycle-exclusion result. No LCYCLE1-owned code is edited.

## Actual carrier and essential hypothesis

Let \`p : CollatzCandidates.Cycles.Path w (1:Int) y\`, where \`w : Words.ExponentWord\` is a literal finite chronological \`List Nat\`, and suppose every exponent **is at least one**:

\[
\forall e\in w,\quad e\ge1.
\]

The actual first step of \`Path.cons\` is \`2^e m=3x+1\`; the tail must be the actual original \`Path v m y\`. Crucially, there is no implicit oddness, exact-valuation, least-period or profile-legality constructor field.

### Lemma T0 — integer first step from 1

For \`e≥1\` and signed integer \`m\`, the equation \`2^e m=4\` has **exactly** these possibilities:

\[
(e,m)=(1,2)\quad\text{or}\quad(e,m)=(2,1).
\]

**Proof.** Since the RHS is strictly positive and the coefficient \`2^e\` is positive, the integer \`m≥1\`. If \`e≥3\`, then \`2^e m≥8>4\`, impossible. With \`e=1\` the equation is \`2m=4\` so \`m=2\`; with \`e=2\`, \`4m=4\` so \`m=1\`. The strictly-positive-letter premise excludes \`e=0\`, for which 1→4 would be possible.

### Lemma T1 — an even state 2 cannot have another positive-exponent step

There is **no** \`Path (f :: v) (2:Int) z\` with \`f≥1\`.
Its actual first edge would be \`2^f m=3·2+1=7\`, an even integer equal to an odd integer, impossible. No positivity of \`m\` is needed.

### Lemma T2 — complete finite path classification

For \`p : Path w (1:Int) y\` whose every exponent is positive, there is some \`k : Nat\` such that exactly one of these forms holds:

\[
\begin{aligned}
&w=[\underbrace{2,\dots,2}_{k}],\quad y=1,\\
&\text{or}\qquad w=[\underbrace{2,\dots,2}_{k},1],\quad y=2.
\end{aligned}
\]

The source list is literal \`List.replicate k 2\`, and the second case is its literal append with \`[1]\`.

**Proof by structural induction on the original Path proof.** For \`Path.nil\`, the word is empty, \`y=1\` and the first alternative holds with \`k=0\`. For \`Path.cons e first rest\`, the first physical source is 1. Lemma T0 gives either \`e=2,m=1\` or \`e=1,m=2\`.

In the former case apply the induction hypothesis **to this very tail** \`rest : Path v 1 y\`, preserving its positive-letter condition, and prepend a literal exponent 2 to either outcome. In the latter case Lemma T1 makes every nonempty \`v\` impossible, so the actual tail is \`Path.nil 2\`, \`y=2\` and \`w=[1]\` (the second alternative at \`k=0\`). The two alternatives have distinct \`y\` and are therefore disjoint.

This proof classifies *all* positive-letter paths beginning at 1, including an open path ending at 2, and requires no independently reconstructed predecessor path.

### Corollary T3 — root-one closed path is exactly the repeated trivial orbit

If \`c : Cycles.RawCycle w\` has \`c.root=1\`, positive letters and is closed at its own physical root, then T2 excludes its second alternative \`y=2\`. Therefore

\[
w=\mathrm{List.replicate}(w.length,2).
\]

In fact every physical intermediate state along \`c.path\` is 1: the literal first-edge equation from source 1 with exponent 2 has only successor 1, and the same reasoning repeats on the actual tail. This includes repeated words \`[2,2]\`, \`[2,2,2]\`; it does **not** claim their least period equals their word length. The length-zero raw cycle also has \`w=[]\`, and \`c.root=1\` is allowed; nonempty guards belong to strict strip theorems.

### Corollary T4 — a nonunit actual phase forces the original physical root above 1

Suppose \`c.root≥1\`, all letters are positive, and there is a **real** nonunit phase:

\`\`\`lean
∃ (s : Nat) (hs : s < w.length) (y : Int)
  (c' : Cycles.RawCycle (w.rotate s)),
  Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧ 1 < y
\`\`\`

Then **\`1<c.root\`**. If instead \`c.root=1\`, T3 gives \`w\` consisting only of literal exponent-2 steps. The supplied physical prefix \`Path (w.take s) 1 y\` is itself a path of exponent-2 steps and must end at 1 (by the actual edge equations), contradicting \`1<y\`. No unproved equality between an independent prefix end and \`RawCycle.rotateAt\`'s witness is needed; the stated nonunit-phase predicate already includes the literal prefix path and physical \`c'.root=y\`.

**Consequence for strict strip:** T4 plus LARCH1/07's *actual-path strict upper bound* C1 gives \`E(w)<2*|w|\` **at the original c.root**, with no need to reroot merely for the inequality. The separately compiled \`rawCycleLowerStripOfNonnegativeRoot\` gives \`|w|<E(w)\`. This avoids formalizing the all-phase odd/exact itinerary before establishing the source nontrivial strip. The end-to-end physical maximum-cut theorem can then use the original same c, not a substituted existential cycle.

The source-to-raw implication “nontrivial positive cycle ⇒ a physical nonunit phase” and exact positive-odd itinerary remain additional obligations. T4 does not deduce source nontriviality from word length, raw divisibility, or a rational periodic orbit.

## Adversarial boundary

- The literal signed-positive raw example \`w=[0,0,3,4]\`, \`1→4→13→5→1\`, is a **counterexample if exponent positivity is omitted**. Its first edge has exponent zero, so T0, T2, T3 and T4 correctly do not apply.
- \`w=[2,2]\`, root 1: all positive letters, but every physical state equals 1. This is a repeated trivial orbit; its length 2 does not make it nontrivial.
- Negative raw \`[1,2]\`, \`-5→-7→-5\`, does not satisfy root≥1 and must not be converted to a natural root by truncation.
- Open path \`w=[2,2,1]\`, \`1→1→1→2\`, is a genuine T2 **second** case; closedness is needed to eliminate it.
- Empty positive-letter word vacuously satisfies the predicate, but the strict-upper theorem still requires a nonempty actual cycle. T2's first case covers it correctly.

## Suggested precise theorem contracts for LCYCLE1 (not implemented)

\`\`\`lean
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
\`\`\`

T4 can then be a source-bridge theorem consuming a literal nonunit phase at
the same \`c\`, or an LARCH1 consumer after an explicitly reviewed LCYCLE1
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
to act on the same original \`c\`. This is source-derived conditional
strengthening, not an exclusion theorem or external novelty claim.
