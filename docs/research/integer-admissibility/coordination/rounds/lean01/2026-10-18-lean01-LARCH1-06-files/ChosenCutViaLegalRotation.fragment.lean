/-!
LARCH1/06 source-only alternative at the actual chosen physical cut.

Not a standalone Lean module; append within a future reviewed/passing
Endpoint source, importing a genuinely compiled LCYCLE1 Rooting module.
Unlike LARCH1/05, it consumes ONLY
  Rooting.rawCycle_exists_legal_rotation,
one of the four Rooting declarations whose actual proof and allowed axiom
output appeared in failed LCYCLE1/07 report 39178961379. It does NOT
consume the fifth Rooting.rawCycle_exists_positive_legal_rotation theorem,
which still contains sorryAx because its module failed compilation.
Even the four proved Rooting declarations cannot be imported until LCYCLE1
repairs the module as an exact whole.

This proposal also removes the independent lower strip premise through
the separately compiler-passing rawCycleLowerStripOfNonnegativeRoot
at LARCH1 commit 3796ca7862bcafc3c650d5bbaad3913f351e7668.
It preserves the original same s, w.rotate s, y, c', X and the same
source strip upper bound/positive letters. No proof elaboration,
axiom output, independent review, replay or adoption is claimed here.
-/
namespace CollatzCandidates.EndpointArithmetic
open ProfileKernel QuotientArithmetic

/-- At the physically selected canonical cut, infer nonnegative then strictly
positive y from the original actual nonnegative raw cycle, not an unfinished
separate positive-root Rooting theorem; source hhi is still explicit. -/
theorem chosenCutEndpointViaLegalRotationNoLowerPremise
    {w : Words.ExponentWord}
    (c : Cycles.RawCycle w)
    (hw : w ≠ []) (hroot : 0 ≤ c.root)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hhi : Words.totalExponent w < 2 * w.length) :
    ∃ (s : Nat) (y : Int) (c' : Cycles.RawCycle (w.rotate s))
      (X : Nat),
      s < w.length ∧ 0 < y ∧
      Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧
      (X : Int) = y ∧ X = c'.root.toNat ∧
      (∀ t : Nat, t ≤ w.length →
        Words.prefixExponent (w.rotate s) t ≤
          t * Words.totalExponent w / w.length) ∧
      (let u := (w.rotate s).length
       let a := wordGapGcd (w.rotate s)
       let k := wordQuotientCount (w.rotate s)
       let H := wordHeight u a k (w.rotate s)
       let D := 2 ^ Words.totalExponent (w.rotate s) - 3 ^ u
       0 < a ∧ 0 < k ∧ a * k < u ∧
         HeightLegal u (floorC u k) H ∧
         coefficientGcd (coefficientWord u k H) = 1 ∧
         Nat.Coprime ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1))
           (D / Nat.gcd D (2 ^ a - 1)) ∧
         0 < X ∧ reducedEndpoint u a k D H X) := by
  obtain ⟨s, hs, y, c', hprefix, hsame, hcut⟩ :=
    Rooting.rawCycle_exists_legal_rotation c hw
  have hsLE : s ≤ w.length := Nat.le_of_lt hs
  have hlen := rotatedWordLength w s hsLE
  have htotal := rotatedTotalExponent w s hsLE
  have hu : 0 < w.length := by
    cases w with
    | nil => contradiction
    | cons _ _ => simp
  have hu' : 0 < (w.rotate s).length := by
    rw [hlen]
    exact hu
  have hlo := rawCycleLowerStripOfNonnegativeRoot c hw hroot
  have hlo' : (w.rotate s).length <
      Words.totalExponent (w.rotate s) := by
    rw [hlen, htotal]
    exact hlo
  have hhi' : Words.totalExponent (w.rotate s) <
      2 * (w.rotate s).length := by
    rw [hlen, htotal]
    exact hhi
  have hpos' := rotatedPositiveLetters w hpos s
  have hcut' : ∀ t, t ≤ (w.rotate s).length →
      Words.prefixExponent (w.rotate s) t ≤
        t * Words.totalExponent (w.rotate s) / (w.rotate s).length := by
    intro t ht
    have ht' : t ≤ w.length := by
      simpa only [hlen] using ht
    simpa only [hlen, htotal] using hcut t ht'
  have hnonneg : 0 ≤ c'.root := by
    rw [hsame]
    exact pathEndNonnegative hprefix hroot
  have hwrot : w.rotate s ≠ [] := by
    intro hnil
    have hlen' : (w.rotate s).length = w.length := hlen
    rw [hnil] at hlen'
    simp only [List.length_nil] at hlen'
    omega
  have hrho : (0 : Int) < (Words.numerator (w.rotate s) : Int) :=
    Int.ofNat_lt.mpr
      (QuotientArithmetic.wordsNumeratorPositive (w.rotate s) hwrot)
  have hy : 0 < y := by
    have hnotzero : y ≠ 0 := by
      intro hz
      have hbal := c'.balance
      rw [hsame, hz, mul_zero] at hbal
      omega
    have hy' : 0 ≤ y := by
      simpa only [hsame] using hnonneg
    omega
  have hend := wordDerivedEndpointOfRawCycle (w.rotate s) c'
    hnonneg hu' hpos' hlo' hhi' hcut'
  refine ⟨s, y, c', c'.root.toNat, hs, hy, hprefix,
    hsame, ?_, rfl, hcut, ?_⟩
  · exact hend.1.trans hsame
  · exact hend.2

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.chosenCutEndpointViaLegalRotationNoLowerPremise
