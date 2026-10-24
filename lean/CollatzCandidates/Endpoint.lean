import CollatzCandidates.Quotient
import Init.Data.Int.Order
import CollatzCandidates.Cycles
import CollatzCandidates.Rooting

/-!
# IAQH endpoint equivalence and the same-root consumer

LARCH1 candidate r2, 2026-10-10. STATUS: UNCOMPILED.
No Lean build, replay, axiom audit, independent acceptance or adoption is
claimed. This imports the exact Profiles/Quotient modules delivered with it and
their LWORD1 r2 Words dependency; all source and artifact pins are in the owned
LARCH1 work file.

Source: IA-quotient-closure-results.md IAQH-R2.3 at baseline
02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf,
blob 85598188154b393be9d1f909d176c4260e6ef9f8; the conditional same-root
consumer is the algebra required by CR13-T4.

The concrete endpoint theorems discharge mass and automatic common content
using the actual legal word/profile and its single shared numerator. D is
fixed by D + 3^u = 2^(u+a*k), and D > 0 licenses gcd cancellation. The literal
positiveDeterminant specialization removes that auxiliary determinant argument.
The positive Nat witness represents the source positive integer root; no
truncated Nat quotient is used to manufacture a rational root.

wordEndpointOfCyclicComposition retains its specified X and actual word. Its
composition premise must still be proved from LCYCLE1's raw cycle at the same
chosen cut. Raw recurrence-to-root, existence of that cut, integer strip and
full cyclic realization remain peer dependencies; they are not constructor
fields or conclusions of this file. Least period is separate. Zero mass and
reduced modulus one are included by the same additive arithmetic.

The r2 wordDerivedEndpointOfComposition appendix computes the source a, k, H
and D from the same word, and derives positivity of its supplied X. It adds no
new realization premise or peer import. Existing r1 declaration bodies remain
unchanged; all added declarations require exact-revision semantic review.
-/

namespace CollatzCandidates.EndpointArithmetic

/-- Cancel automatic content in the exact equation at a specified root.
This is IAQH-R2.3's algebra after the source-derived mass/content lemmas.
-/
theorem sameRootBalanceIff (D Q rho0 rho S C X : ℕ)
    (hC : 0 < C) (hCD : C ∣ D) (hCQ : C ∣ Q) (hCrho0 : C ∣ rho0)
    (hmass : rho + Q * S = rho0) :
    D * X = rho ↔
      (D / C) * X + (Q / C) * S = rho0 / C := by
  have hfactor :
      C * ((D / C) * X + (Q / C) * S) = D * X + Q * S := by
    calc
      C * ((D / C) * X + (Q / C) * S) =
          (C * (D / C)) * X + (C * (Q / C)) * S := by ring
      _ = D * X + Q * S := by
        rw [Nat.mul_div_cancel' hCD, Nat.mul_div_cancel' hCQ]
  constructor
  · intro hroot
    apply Nat.mul_left_cancel hC
    calc
      C * ((D / C) * X + (Q / C) * S) = D * X + Q * S := hfactor
      _ = rho0 := by rw [hroot]; exact hmass
      _ = C * (rho0 / C) := (Nat.mul_div_cancel' hCrho0).symm
  · intro hred
    have hbig := congrArg (fun y : ℕ => C * y) hred
    rw [hfactor, Nat.mul_div_cancel' hCrho0] at hbig
    exact Nat.add_right_cancel (hbig.trans hmass.symm)

/-- Existence form of IAQH-R2.3, still only the generic arithmetic step.
The numerator positivity assumption is supplied by the nonempty shared word.
-/
theorem positiveEndpointIff (D Q rho0 rho S C : ℕ)
    (hC : 0 < C) (hCD : C ∣ D) (hCQ : C ∣ Q) (hCrho0 : C ∣ rho0)
    (hmass : rho + Q * S = rho0) (hrho : 0 < rho) :
    D ∣ rho ↔ ∃ X : ℕ, 0 < X ∧
      (D / C) * X + (Q / C) * S = rho0 / C := by
  constructor
  · rintro ⟨X, hX⟩
    have hXpos : 0 < X := by
      by_contra hn
      have hXzero : X = 0 := by omega
      rw [hXzero, Nat.mul_zero] at hX
      omega
    refine ⟨X, hXpos, ?_⟩
    exact (sameRootBalanceIff D Q rho0 rho S C X hC hCD hCQ hCrho0 hmass).mp
      hX.symm
  · rintro ⟨X, _, hX⟩
    refine ⟨X, ?_⟩
    exact ((sameRootBalanceIff D Q rho0 rho S C X hC hCD hCQ hCrho0 hmass).mpr
      hX).symm

/-- Composition determines the equation at this very root, not an unrelated
existentially obtained state. The cyclic-composition premise comes from the
shared word and actual rotated cycle, and hdet is proved on the positive strip.
-/
theorem rootEquationOfCyclicComposition (D n u rho X : ℕ)
    (hdet : D + 3 ^ u = 2 ^ n)
    (hcycle : 2 ^ n * X = 3 ^ u * X + rho) :
    D * X = rho := by
  have h := hcycle
  rw [← hdet, add_mul] at h
  omega

/-- The exact same-root reduced endpoint supplied by a cyclic composition. -/
theorem reducedEndpointOfCyclicComposition (D Q n u rho0 rho S C X : ℕ)
    (hC : 0 < C) (hCD : C ∣ D) (hCQ : C ∣ Q) (hCrho0 : C ∣ rho0)
    (hmass : rho + Q * S = rho0)
    (hdet : D + 3 ^ u = 2 ^ n)
    (hcycle : 2 ^ n * X = 3 ^ u * X + rho) :
    (D / C) * X + (Q / C) * S = rho0 / C := by
  exact (sameRootBalanceIff D Q rho0 rho S C X hC hCD hCQ hCrho0 hmass).mp
    (rootEquationOfCyclicComposition D n u rho X hdet hcycle)

/- Actual legal-word/profile endpoint adapter; uncompiled candidate fragment.
   Insert after the generic EndpointArithmetic lemmas, in that namespace. -/

open ProfileKernel QuotientArithmetic

/-- IAQH-R2.3 in additive Nat form. This is only the endpoint equation; a
legal profile, determinant balance and a positive root remain explicit at uses.
The baseline is the shared numerator of the actual zero-height word. -/
def reducedEndpoint (u a k D : Nat) (H : Nat → Nat) (X : Nat) : Prop :=
  (D / Nat.gcd D (2 ^ a - 1)) * X +
      ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1)) * weightedMass u a k H =
    baselineNumerator u a k / Nat.gcd D (2 ^ a - 1)

/-- The exact reduced equation at this specified root of the actual word.
Automatic content and the mass identity are proved, not caller assumptions. -/
theorem wordEndpointIff {u a k D : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (hD : 0 < D) (hdet : D + 3 ^ u = 2 ^ (u + a * k)) (X : Nat) :
    D * X = Words.numerator w ↔
      reducedEndpoint u a k D (wordHeight u a k w) X := by
  exact sameRootBalanceIff D (2 ^ a - 1) (baselineNumerator u a k)
    (Words.numerator w) (weightedMass u a k (wordHeight u a k w))
    (Nat.gcd D (2 ^ a - 1)) X
    (Nat.gcd_pos_of_pos_left _ hD)
    (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)
    (baselineGcdContent hu hdet) (wordMassBalance hu ha hw)

/-- The same equivalence for a legal height profile and its actual shared word. -/
theorem profileEndpointIff {u a k D : Nat} {H : Nat → Nat}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H)
    (hD : 0 < D) (hdet : D + 3 ^ u = 2 ^ (u + a * k)) (X : Nat) :
    D * X = Words.numerator (wordFromHeight u a k H) ↔
      reducedEndpoint u a k D H X := by
  exact sameRootBalanceIff D (2 ^ a - 1) (baselineNumerator u a k)
    (Words.numerator (wordFromHeight u a k H)) (weightedMass u a k H)
    (Nat.gcd D (2 ^ a - 1)) X
    (Nat.gcd_pos_of_pos_left _ hD)
    (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)
    (baselineGcdContent hu hdet) (profileMassBalance hu hH)

/-- IAQH-R2.3 on the original legal word. Its positive Nat witness is a positive
integer; full cyclic realization remains the shared Cycles consumer theorem. -/
theorem positiveWordEndpointIff {u a k D : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (hD : 0 < D) (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    D ∣ Words.numerator w ↔ ∃ X : Nat, 0 < X ∧
      reducedEndpoint u a k D (wordHeight u a k w) X := by
  exact positiveEndpointIff D (2 ^ a - 1) (baselineNumerator u a k)
    (Words.numerator w) (weightedMass u a k (wordHeight u a k w))
    (Nat.gcd D (2 ^ a - 1))
    (Nat.gcd_pos_of_pos_left _ hD)
    (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)
    (baselineGcdContent hu hdet) (wordMassBalance hu ha hw)
    (legalWordNumeratorPositive hu hw)

/-- IAQH-R2.3 on every legal finite height profile, with no exact-gcd or
least-period premise added to its divisor-a domain. -/
theorem positiveProfileEndpointIff {u a k D : Nat} {H : Nat → Nat}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H)
    (hD : 0 < D) (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    D ∣ Words.numerator (wordFromHeight u a k H) ↔
      ∃ X : Nat, 0 < X ∧ reducedEndpoint u a k D H X := by
  exact positiveEndpointIff D (2 ^ a - 1) (baselineNumerator u a k)
    (Words.numerator (wordFromHeight u a k H)) (weightedMass u a k H)
    (Nat.gcd D (2 ^ a - 1))
    (Nat.gcd_pos_of_pos_left _ hD)
    (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right _ _)
    (baselineGcdContent hu hdet) (profileMassBalance hu hH)
    (profileNumeratorPositive hu H)

/-- Source-domain specialization: D is literally 2^(u+a*k)-3^u and is positive.
No independent determinant or mass/content hypotheses survive in this API. -/
theorem positiveDeterminantProfileEndpointIff {u a k : Nat} {H : Nat → Nat}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H)
    (hpow : 3 ^ u < (2 : Nat) ^ (u + a * k)) :
    positiveDeterminant u a k ∣ Words.numerator (wordFromHeight u a k H) ↔
      ∃ X : Nat, 0 < X ∧
        reducedEndpoint u a k (positiveDeterminant u a k) H X := by
  exact positiveProfileEndpointIff hu hH
    (positiveDeterminant_positive u a k hpow)
    (positiveDeterminant_balance u a k (Nat.le_of_lt hpow))

/-- Conditional same-root assembly on the actual word. The composition premise
must be supplied by LCYCLE1 from the actual raw cycle at its retained cut.
This theorem itself neither defines a RawCycle nor proves cut/strip existence. -/
theorem wordEndpointOfCyclicComposition {u a k D X : Nat}
    {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (hD : 0 < D) (hdet : D + 3 ^ u = 2 ^ (u + a * k))
    (hcycle : 2 ^ Words.totalExponent w * X =
      3 ^ w.length * X + Words.numerator w) :
    reducedEndpoint u a k D (wordHeight u a k w) X := by
  have hcycle' : 2 ^ (u + a * k) * X = 3 ^ u * X + Words.numerator w := by
    simpa only [hw.1, hw.2.1] using hcycle
  exact (wordEndpointIff hu ha hw hD hdet X).mp
    (rootEquationOfCyclicComposition D (u + a * k) u
      (Words.numerator w) X hdet hcycle')

/-- In a positive endpoint, the source subtraction has a strict valid bound.
This holds also for zero mass and reduced modulus one. -/
theorem reducedEndpoint_strictMassBound {u a k D X : Nat} {H : Nat → Nat}
    (hD : 0 < D) (hX : 0 < X) (h : reducedEndpoint u a k D H X) :
    ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1)) * weightedMass u a k H <
      baselineNumerator u a k / Nat.gcd D (2 ^ a - 1) := by
  have hquot := Nat.div_gcd_pos_of_pos_left (2 ^ a - 1) hD
  have hprod := Nat.mul_pos hquot hX
  unfold reducedEndpoint at h
  omega

/-- The source's subtraction spelling follows from the proved additive balance. -/
theorem reducedEndpoint_sourceSubtraction {u a k D X : Nat} {H : Nat → Nat}
    (h : reducedEndpoint u a k D H X) :
    baselineNumerator u a k / Nat.gcd D (2 ^ a - 1) -
        ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1)) * weightedMass u a k H =
      (D / Nat.gcd D (2 ^ a - 1)) * X := by
  unfold reducedEndpoint at h
  omega

/-- Conditional CR13 input adapter with a, k, H and D computed from this same
word. Positivity/strip/cut/composition are still actual-word input facts whose
origin in LCYCLE1's raw cycle must be proved separately. The supplied X is
retained, and its positivity is derived instead of introducing another root. -/
theorem wordDerivedEndpointOfComposition (w : Words.ExponentWord) (X : Nat)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hcut : ∀ t, t ≤ w.length →
      Words.prefixExponent w t ≤ t * Words.totalExponent w / w.length)
    (hpow : 3 ^ w.length < (2 : Nat) ^ Words.totalExponent w)
    (hcycle : 2 ^ Words.totalExponent w * X =
      3 ^ w.length * X + Words.numerator w) :
    let u := w.length
    let a := wordGapGcd w
    let k := wordQuotientCount w
    let H := wordHeight u a k w
    let D := 2 ^ Words.totalExponent w - 3 ^ u
    0 < a ∧ 0 < k ∧ a * k < u ∧
      HeightLegal u (floorC u k) H ∧
      coefficientGcd (coefficientWord u k H) = 1 ∧
      Nat.Coprime ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1))
        (D / Nat.gcd D (2 ^ a - 1)) ∧
      0 < X ∧ reducedEndpoint u a k D H X := by
  have hp := word_source_parameters w hu hpos hlo hhi hcut
  have hw := hp.2.2.2.2.1
  have hD : 0 < (2 : Nat) ^ Words.totalExponent w - 3 ^ w.length := by
    omega
  have hdet : ((2 : Nat) ^ Words.totalExponent w - 3 ^ w.length) +
      3 ^ w.length = 2 ^ (w.length + wordGapGcd w * wordQuotientCount w) := by
    calc
      _ = 2 ^ Words.totalExponent w := Nat.sub_add_cancel (Nat.le_of_lt hpow)
      _ = _ := by rw [hp.2.2.1]
  have hend := wordEndpointOfCyclicComposition hu hp.1 hw hD hdet hcycle
  have hroot := (wordEndpointIff hu hp.1 hw hD hdet X).mpr hend
  have hrho := legalWordNumeratorPositive hu hw
  have hX : 0 < X := by
    by_contra hn
    have hz : X = 0 := by omega
    rw [hz, Nat.mul_zero] at hroot
    omega
  exact ⟨hp.1, hp.2.1, hp.2.2.2.1, wordHeight_legal hu hp.1 hw,
    hp.2.2.2.2.2, reducedFactorsCoprime _ _ hD, hX, hend⟩


/-- For a nonempty shared chronological word, actual natural cyclic
composition forces the strict determinant power inequality. It is not an
independent cycle hypothesis. The root need not be assumed positive: if it
were zero, composition would contradict numerator positivity. -/
theorem compositionImpliesStrictPower (w : Words.ExponentWord) (X : Nat)
    (hw : w ≠ [])
    (hcycle : 2 ^ Words.totalExponent w * X =
      3 ^ w.length * X + Words.numerator w) :
    3 ^ w.length < (2 : Nat) ^ Words.totalExponent w := by
  have hrho : 0 < Words.numerator w :=
    wordsNumeratorPositive w hw
  by_contra hbad
  have hle : (2 : Nat) ^ Words.totalExponent w ≤ 3 ^ w.length :=
    Nat.le_of_not_gt hbad
  have hmul := Nat.mul_le_mul_right X hle
  omega

/-- Same-word / same-state endpoint package with strict determinant power
inequality derived from cyclic composition, not requested from the caller.
The source strip, prefix cut and actual closed composition still need to come
from the raw positive nontrivial cycle and its chosen rotation. -/
theorem wordDerivedEndpointOfCompositionNoPowerPremise (w : Words.ExponentWord)
    (X : Nat)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hcut : ∀ t, t ≤ w.length →
      Words.prefixExponent w t ≤ t * Words.totalExponent w / w.length)
    (hcycle : 2 ^ Words.totalExponent w * X =
      3 ^ w.length * X + Words.numerator w) :
    let u := w.length
    let a := wordGapGcd w
    let k := wordQuotientCount w
    let H := wordHeight u a k w
    let D := 2 ^ Words.totalExponent w - 3 ^ u
    0 < a ∧ 0 < k ∧ a * k < u ∧
      HeightLegal u (floorC u k) H ∧
      coefficientGcd (coefficientWord u k H) = 1 ∧
      Nat.Coprime ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1))
        (D / Nat.gcd D (2 ^ a - 1)) ∧
      0 < X ∧ reducedEndpoint u a k D H X := by
  have hw : w ≠ [] := by
    intro hz
    simp [hz] at hu
  exact wordDerivedEndpointOfComposition w X hu hpos hlo hhi hcut
    (compositionImpliesStrictPower w X hw hcycle) hcycle

end CollatzCandidates.EndpointArithmetic

/-!
LARCH1/03 selective axiom diagnostics. These preserve the original 31-name
print scope and include both later composition declarations. This is not a
full imported-closure policy check or kernel replay. Exact execution evidence
belongs to the immutable hosted report for this source commit.
-/

#print axioms CollatzCandidates.ProfileKernel.floor_mechanical_decomposition
#print axioms CollatzCandidates.ProfileKernel.floor_residue_lt
#print axioms CollatzCandidates.ProfileKernel.floorC_zero_or_one
#print axioms CollatzCandidates.ProfileKernel.prefixWord_recover
#print axioms CollatzCandidates.ProfileKernel.wordHeight_legal
#print axioms CollatzCandidates.ProfileKernel.wordHeight_prefix
#print axioms CollatzCandidates.ProfileKernel.wordHeight_ordinary
#print axioms CollatzCandidates.ProfileKernel.wordFromHeight_legal
#print axioms CollatzCandidates.ProfileKernel.wordHeight_wordFromHeight
#print axioms CollatzCandidates.ProfileKernel.wordFromHeight_wordHeight
#print axioms CollatzCandidates.ProfileKernel.wordHeight_exactGapGcd_iff
#print axioms CollatzCandidates.QuotientArithmetic.wordsNumerator_eq_range
#print axioms CollatzCandidates.QuotientArithmetic.profileCellSubtractionsExact
#print axioms CollatzCandidates.QuotientArithmetic.cellWeightPositive
#print axioms CollatzCandidates.QuotientArithmetic.wordMassBalance
#print axioms CollatzCandidates.QuotientArithmetic.profileMassBalance
#print axioms CollatzCandidates.QuotientArithmetic.wordGcdContent
#print axioms CollatzCandidates.QuotientArithmetic.profileGcdContent
#print axioms CollatzCandidates.QuotientArithmetic.baselineGcdContent
#print axioms CollatzCandidates.QuotientArithmetic.reducedFactorsCoprime
#print axioms CollatzCandidates.EndpointArithmetic.wordEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.profileEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.positiveWordEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.positiveProfileEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.positiveDeterminantProfileEndpointIff
#print axioms CollatzCandidates.EndpointArithmetic.wordEndpointOfCyclicComposition
#print axioms CollatzCandidates.EndpointArithmetic.reducedEndpoint_strictMassBound
#print axioms CollatzCandidates.EndpointArithmetic.reducedEndpoint_sourceSubtraction
#print axioms CollatzCandidates.ProfileKernel.word_coefficient_total_eq_quotientCount
#print axioms CollatzCandidates.ProfileKernel.word_source_parameters
#print axioms CollatzCandidates.EndpointArithmetic.wordDerivedEndpointOfComposition
#print axioms CollatzCandidates.EndpointArithmetic.compositionImpliesStrictPower
#print axioms CollatzCandidates.EndpointArithmetic.wordDerivedEndpointOfCompositionNoPowerPremise

/-!
# Proposed signed-cycle consumer for the LARCH1 endpoint

SOURCE-ONLY DRAFT. No Lean execution, compilation, acceptance or integration is
claimed for this file. Material LARCH1 coauthor contribution; it is not an
independent review of LCYCLE1.

Consumed source revisions:
* LCYCLE1 Cycles.lean: dc75d52774884410e0c5eb988a7063b2cbbca200,
  blob 73b5185488ec09270328f58f67b3a16a3e8652ee.
* LARCH1 Endpoint.lean: 0d5e43ed0eeed188f5904edc5f0bfcb5917e4518.
* Core Int definitions/order: Lean v4.34.1.
* Mathlib Int ring instance: d13f23b723b8a846827a245b89c10fc7d3f11612.

These declarations consume LCYCLE1's actual signed Path and RawCycle and the
single shared Words numerator. They add no cycle carrier or legality fields.
The natural composition is supplied by the peer's RawCycle.balanceNat, which
in turn consumes Path.balanceNat. Nonnegativity licenses the exact toNat root
equality. Path balance propagates that sign fact to a chosen rotation, so the
chosen root need not receive a second independent sign premise.

For the final endpoint, positive letters, the strict source strip and the actual
floor prefix cut remain external word facts. No Rooting module is imported;
the actual prefix-cut fact remains an explicit caller premise in this proposal.
No independent strict determinant power premise is added: the endpoint derives
it from the actual natural composition. The signed determinant is never changed
to truncated natural subtraction before that derivation.
-/

namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- A nonnegative initial state yields a nonnegative final state along the
actual path. This uses raw chronological composition and no word legality. -/
theorem pathEndNonnegative {w : Words.ExponentWord} {x y : Int}
    (hp : Cycles.Path w x y) (hx : 0 ≤ x) : 0 ≤ y := by
  have htwo : 0 < (2 : Int) ^ Words.totalExponent w := by
    change (0 : Int) < ((2 ^ Words.totalExponent w : Nat) : Int)
    exact Int.ofNat_lt.mpr (Nat.two_pow_pos _)
  have hthree : 0 ≤ (3 : Int) ^ w.length := by
    change (0 : Int) ≤ ((3 ^ w.length : Nat) : Int)
    exact Int.natCast_nonneg _
  have hproduct : 0 ≤ (2 : Int) ^ Words.totalExponent w * y := by
    rw [hp.balance]
    exact Int.add_nonneg (Int.mul_nonneg hthree hx)
      (Int.natCast_nonneg (Words.numerator w))
  exact Int.nonneg_of_mul_nonneg_right hproduct htwo

/-- Retain LCYCLE1's actual prefix path and selected signed state while deriving
the sign premise needed by the Nat consumer. No cut legality is asserted. -/
theorem rawCycleRotateAtNonnegative {w : Words.ExponentWord}
    (c : Cycles.RawCycle w) (hroot : 0 ≤ c.root)
    (s : Nat) (hs : s ≤ w.length) :
    ∃ (y : Int) (c' : Cycles.RawCycle (w.rotate s)),
      Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧ 0 ≤ c'.root := by
  obtain ⟨y, c', hprefix, hsame⟩ := c.rotateAt s hs
  refine ⟨y, c', hprefix, hsame, ?_⟩
  rw [hsame]
  exact pathEndNonnegative hprefix hroot

/-- Conditional endpoint for the actual signed cycle at its supplied cut.
All parameters come from this word, and the first conclusion certifies that
the retained Nat root is exactly the supplied signed physical root.

When called after rawCycleRotateAtNonnegative, every word premise below must
refer to the same rotated word, and c must be that theorem's returned cycle. -/
theorem wordDerivedEndpointOfRawCycle (w : Words.ExponentWord)
    (c : Cycles.RawCycle w) (hroot : 0 ≤ c.root)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hcut : ∀ t, t ≤ w.length →
      Words.prefixExponent w t ≤ t * Words.totalExponent w / w.length) :
    let X := c.root.toNat
    let u := w.length
    let a := wordGapGcd w
    let k := wordQuotientCount w
    let H := wordHeight u a k w
    let D := 2 ^ Words.totalExponent w - 3 ^ u
    (X : Int) = c.root ∧
      0 < a ∧ 0 < k ∧ a * k < u ∧
      HeightLegal u (floorC u k) H ∧
      coefficientGcd (coefficientWord u k H) = 1 ∧
      Nat.Coprime ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1))
        (D / Nat.gcd D (2 ^ a - 1)) ∧
      0 < X ∧ reducedEndpoint u a k D H X := by
  have hX := Int.toNat_of_nonneg hroot
  refine ⟨hX, ?_⟩
  exact wordDerivedEndpointOfCompositionNoPowerPremise w c.root.toNat
    hu hpos hlo hhi hcut (c.balanceNat c.root.toNat hX.symm)

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.pathEndNonnegative
#print axioms CollatzCandidates.EndpointArithmetic.rawCycleRotateAtNonnegative
#print axioms CollatzCandidates.EndpointArithmetic.wordDerivedEndpointOfRawCycle

/-!
LARCH1/04 source-only rotation assembly; not compiled, independently reviewed,
checked for complete axiom closure, or promoted. The three earlier signed-state
declarations above are also still uncompiled. This appendix supplies literal
length/exponent transport before reusing the identical physical rotation root.
The rotated positive-letter predicate and prefix cut are still inputs; they
remain obligations of LCYCLE1's source-derived chosen cut.
-/

namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- Rotation retains the literal number of odd-step letters, including empty
words. This uses the same word rotated at the actual path split. -/
theorem rotatedWordLength (w : Words.ExponentWord)
    (s : Nat) (hs : s ≤ w.length) :
    (w.rotate s).length = w.length := by
  rw [List.rotate_eq_drop_append_take hs, List.length_append]
  simp only [List.length_drop, List.length_take]
  omega

/-- Rotation retains the literal sum of the same chronological exponents.
It does not replace the word by an existentially equal-weight word. -/
theorem rotatedTotalExponent (w : Words.ExponentWord)
    (s : Nat) (hs : s ≤ w.length) :
    Words.totalExponent (w.rotate s) = Words.totalExponent w := by
  have hparts : Words.totalExponent w =
      Words.totalExponent (w.take s) + Words.totalExponent (w.drop s) := by
    simpa only [List.take_append_drop] using
      (Words.totalExponent_append (w.take s) (w.drop s))
  rw [List.rotate_eq_drop_append_take hs, Words.totalExponent_append]
  omega

/-- Conditional full endpoint package for the physically rotated raw cycle.
The resulting y and c' are those obtained by splitting the original actual
path at s; the Nat root X is *definitionally* c'.root.toNat, with its cast
proved equal to y. Original-word strip bounds transfer by rotation.

An eventual maximum-cut theorem can supply s and the missing rotated hcut;
this statement DOES NOT infer the cut from arbitrary s or a bare maximum.
The rotated positive-letter predicate remains a supplied fact, and there is
no assumption/conclusion about least period or one-root sufficiency. -/
theorem wordDerivedEndpointOfPhysicallyRotatedCycle
    {w : Words.ExponentWord}
    (c : Cycles.RawCycle w) (hroot : 0 ≤ c.root)
    (s : Nat) (hs : s ≤ w.length)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < (w.rotate s).length →
      1 ≤ (w.rotate s).getD i 0)
    (hlo : w.length < Words.totalExponent w)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hcut : ∀ t, t ≤ (w.rotate s).length →
      Words.prefixExponent (w.rotate s) t ≤
        t * Words.totalExponent (w.rotate s) / (w.rotate s).length) :
    ∃ (y : Int) (c' : Cycles.RawCycle (w.rotate s)) (X : Nat),
      Cycles.Path (w.take s) c.root y ∧
      c'.root = y ∧
      (X : Int) = y ∧
      X = c'.root.toNat ∧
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
  have hlen := rotatedWordLength w s hs
  have htotal := rotatedTotalExponent w s hs
  have hu' : 0 < (w.rotate s).length := by
    rw [hlen]
    exact hu
  have hlo' : (w.rotate s).length <
      Words.totalExponent (w.rotate s) := by
    rw [hlen, htotal]
    exact hlo
  have hhi' : Words.totalExponent (w.rotate s) <
      2 * (w.rotate s).length := by
    rw [hlen, htotal]
    exact hhi
  obtain ⟨y, c', hprefix, hsame, hnonneg⟩ :=
    rawCycleRotateAtNonnegative c hroot s hs
  have hend := wordDerivedEndpointOfRawCycle (w.rotate s)
    c' hnonneg hu' hpos hlo' hhi' hcut
  refine ⟨y, c', c'.root.toNat, hprefix, hsame, ?_, rfl, ?_⟩
  · exact hend.1.trans hsame
  · exact hend.2

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.rotatedWordLength
#print axioms CollatzCandidates.EndpointArithmetic.rotatedTotalExponent
#print axioms CollatzCandidates.EndpointArithmetic.wordDerivedEndpointOfPhysicallyRotatedCycle

/-!
LARCH1/06 strengthened source-domain inference. The actual cyclic composition
and nonnegative physical root imply the lower source strip, with no new
integrality/legality constructor, least-period premise, or unrelated witness.
The strict upper strip for nontrivial positive cycles is still separate.
-/
namespace CollatzCandidates.EndpointArithmetic

/-- The lower half of the nontrivial source strip is automatic for an actual
nonempty raw signed cycle when the original physical root is nonnegative.
It does not apply to negative-root raw cycles. -/
theorem rawCycleLowerStripOfNonnegativeRoot
    {w : Words.ExponentWord}
    (c : Cycles.RawCycle w) (hw : w ≠ [])
    (hroot : 0 ≤ c.root) :
    w.length < Words.totalExponent w := by
  have hX := Int.toNat_of_nonneg hroot
  have hbalance := c.balanceNat c.root.toNat hX.symm
  have hpow := compositionImpliesStrictPower w c.root.toNat hw hbalance
  have h23 (u : Nat) : (2 : Nat) ^ u ≤ 3 ^ u := by
    induction u with
    | zero => simp
    | succ u ih =>
        simp only [pow_succ]
        omega
  by_contra hn
  have hnle : Words.totalExponent w ≤ w.length :=
    Nat.le_of_not_gt hn
  have htwo :
      (2 : Nat) ^ Words.totalExponent w ≤
        (2 : Nat) ^ w.length :=
    Nat.pow_le_pow_right (by decide) hnle
  have hle := htwo.trans (h23 w.length)
  omega

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.rawCycleLowerStripOfNonnegativeRoot

/-!
LARCH1/06 same-root conditional consumers with no caller lower-strip
assumption. This lower strip is a proved fact of the original actual
nonnegative raw cycle. No new root or phase is selected.
-/
namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- Original actual-word endpoint, deriving the lower strip at the same
physical root rather than accepting it from an unrelated caller. -/
theorem wordDerivedEndpointOfRawCycleNoLowerPremise (w : Words.ExponentWord)
    (c : Cycles.RawCycle w) (hroot : 0 ≤ c.root)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hcut : ∀ t, t ≤ w.length →
      Words.prefixExponent w t ≤ t * Words.totalExponent w / w.length) :
    let X := c.root.toNat
    let u := w.length
    let a := wordGapGcd w
    let k := wordQuotientCount w
    let H := wordHeight u a k w
    let D := 2 ^ Words.totalExponent w - 3 ^ u
    (X : Int) = c.root ∧
      0 < a ∧ 0 < k ∧ a * k < u ∧
      HeightLegal u (floorC u k) H ∧
      coefficientGcd (coefficientWord u k H) = 1 ∧
      Nat.Coprime ((2 ^ a - 1) / Nat.gcd D (2 ^ a - 1))
        (D / Nat.gcd D (2 ^ a - 1)) ∧
      0 < X ∧ reducedEndpoint u a k D H X := by
  have hw : w ≠ [] := by
    intro hz
    simp [hz] at hu
  exact wordDerivedEndpointOfRawCycle w c hroot hu hpos
    (rawCycleLowerStripOfNonnegativeRoot c hw hroot) hhi hcut

/-- Physically rotated endpoint preserves the exact supplied s,y,c',X and
derives the original lower strip from the same c.root. -/
theorem wordDerivedEndpointOfPhysicallyRotatedCycleNoLowerPremise
    {w : Words.ExponentWord}
    (c : Cycles.RawCycle w) (hroot : 0 ≤ c.root)
    (s : Nat) (hs : s ≤ w.length)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < (w.rotate s).length →
      1 ≤ (w.rotate s).getD i 0)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hcut : ∀ t, t ≤ (w.rotate s).length →
      Words.prefixExponent (w.rotate s) t ≤
        t * Words.totalExponent (w.rotate s) / (w.rotate s).length) :
    ∃ (y : Int) (c' : Cycles.RawCycle (w.rotate s)) (X : Nat),
      Cycles.Path (w.take s) c.root y ∧
      c'.root = y ∧
      (X : Int) = y ∧
      X = c'.root.toNat ∧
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
  have hw : w ≠ [] := by
    intro hz
    simp [hz] at hu
  exact wordDerivedEndpointOfPhysicallyRotatedCycle c hroot s hs hu hpos
    (rawCycleLowerStripOfNonnegativeRoot c hw hroot) hhi hcut

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.wordDerivedEndpointOfRawCycleNoLowerPremise
#print axioms CollatzCandidates.EndpointArithmetic.wordDerivedEndpointOfPhysicallyRotatedCycleNoLowerPremise

/-!
LARCH1/07 modular Endpoint consumer; exact local candidate, not an
accepted namespace or proof of physical-cut existence.

This theorem TAKES a proof of a physical cut certificate of exactly the
shape LCYCLE1 Rooting.rawCycle_exists_legal_rotation intends to supply.
It does not import Rooting or construct another cyclic root/cut witness.
The original RawCycle c, word w, chronological prefix y, actual rotated
c', y=c'.root, and final X=c'.root.toNat are one proof-linked chain.
The original upper source strip and positive letters remain explicit;
the lower strip is derived by the already compiler-passing lemma.
The prerequisite statement is an ordinary theorem parameter, not a
new RawCycle field or axiom. No Lean build credit for this appendix yet.
-/

namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- Literal rotation transports the already supplied original positive
letter predicate; LARCH1/05 proof text re-used without change. -/
theorem rotatedPositiveLetters (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (s : Nat) :
    ∀ i, i < (w.rotate s).length →
      1 ≤ (w.rotate s).getD i 0 := by
  have hmem : ∀ e : Nat, e ∈ w → 1 ≤ e := by
    intro e he
    obtain ⟨i, hi, heq⟩ := List.getElem_of_mem he
    have hitem : 1 ≤ w[i]'hi := by
      simpa only [List.getElem_eq_getD (0 : Nat)] using hpos i hi
    simpa only [heq] using hitem
  intro i hi
  have hitem : 1 ≤ (w.rotate s)[i]'hi :=
    hmem _ ((List.mem_rotate).mp (List.getElem_mem hi))
  simpa only [List.getElem_eq_getD (0 : Nat)] using hitem

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.rotatedPositiveLetters

namespace CollatzCandidates.EndpointArithmetic
open ProfileKernel QuotientArithmetic

/-- At the physically selected canonical cut, infer nonnegative then strictly
positive y from the original actual nonnegative raw cycle, not an unfinished
separate positive-root Rooting theorem; source hhi is still explicit. -/
theorem endpointOfExplicitPhysicalLegalCutNoLowerPremise
    {w : Words.ExponentWord}
    (c : Cycles.RawCycle w)
    (hw : w ≠ []) (hroot : 0 ≤ c.root)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hchosen : ∃ (s : Nat) (hs : s < w.length)
        (y : Int) (c' : Cycles.RawCycle (w.rotate s)),
      Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧
      (∀ t : Nat, t ≤ w.length →
        Words.prefixExponent (w.rotate s) t ≤
          t * Words.totalExponent w / w.length)) :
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
  obtain ⟨s, hs, y, c', hprefix, hsame, hcut⟩ := hchosen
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

#print axioms CollatzCandidates.EndpointArithmetic.endpointOfExplicitPhysicalLegalCutNoLowerPremise

/-!
LARCH1/08 actual canonical-cut application.

This theorem is a thin consumer of compiled
Rooting.rawCycle_exists_legal_rotation for the identical supplied
Cycles.RawCycle w. It introduces no independent positive/nonnegative
state or unrelated cut. The original nontrivial strict upper strip,
positive letters and nonnegative physical root remain caller hypotheses.

Compile, source review, imported acceptance closure and replay
are separate evidence gates.
-/

namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- The same physical maximizing cut and root, with no independent cut premise.
Input strip is strictly upper only; the actual nonnegative rooted cycle
supplies lower strip. All u,a,k,H,D belong to that rotated chronological word. -/
theorem endpointOfActuallyChosenRawCycleNoLowerPremise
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
  exact endpointOfExplicitPhysicalLegalCutNoLowerPremise c hw hroot hpos hhi
    (Rooting.rawCycle_exists_legal_rotation c hw)

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.endpointOfActuallyChosenRawCycleNoLowerPremise

/-!
LARCH1/08 final thin source-to-endpoint corollary.

The input is an actual literal signed integer closed RawCycle whose original
physical root is strictly above 1 and whose chronological exponent letters
are positive. Compiled LCYCLE1/08 strict strip supplies the missing upper
bound for THIS root and THIS word; the earlier chosen-cut consumer supplies
the same actual phase s, rotated c', physical y, and Nat X.
No unrelated root, assumed prefix cut or least-period assertion is added.
This is still candidate code; independent scope review, complete accepted
origin/axiom audit, leanchecker replay and adoption belong to later gates.
-/

namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- Conditional CR13 physical same-root endpoint for a nonempty nonunit
positive raw integer cycle. Both source strip inequalities and the physical
maximizing cut are derived from checked real-cycle provider theorems. -/
theorem endpointOfNontrivialPositiveRawCycle
    {w : Words.ExponentWord}
    (c : Cycles.RawCycle w)
    (hw : w ≠ []) (hroot : 1 < c.root)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0) :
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
  have hnonneg : (0 : Int) ≤ c.root := by omega
  have hhi : Words.totalExponent w < 2 * w.length :=
    (Cycles.RawCycle.strict_strip_of_root_gt_one c hw hroot).2
  exact endpointOfActuallyChosenRawCycleNoLowerPremise c hw hnonneg hpos hhi

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.endpointOfNontrivialPositiveRawCycle

/-!
LEAN02 LARCH2/01: composed one-root divisor -> one physical positive nonunit
cycle -> canonical physical cut -> reduced quotient endpoint. The actual
constructed `c` is retained in the statement, as are its actual integer root,
balance, rotated path and cut root. This proves a compressed positive-exponent
interface only; translating a source binary cycle and least-period interpretation
remain separate obligations.
-/

namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- A positive integer one-root divisor with numerator different from the
determinant constructs the *same* nonunit RawCycle passed to the already checked
endpoint. No raw cycle, upper strip, positive root, or maximizing cut is assumed
by the caller. The returned root equality is for this physical c, and X is the
Nat cast of the actual selected rotated root. -/
theorem endpointOfNontrivialOneRootDivisor
    (w : Words.ExponentWord)
    (hw : w ≠ [])
    (hletters : ∀ e ∈ w, 0 < e)
    (hD : 0 < Cycles.determinant w)
    (hdiv : Cycles.determinant w ∣ (Words.numerator w : ℤ))
    (hnontrivial : (Words.numerator w : ℤ) ≠ Cycles.determinant w) :
    ∃ c : Cycles.RawCycle w,
      1 < c.root ∧
      w.length < Words.totalExponent w ∧
      Words.totalExponent w < 2 * w.length ∧
      Cycles.determinant w * c.root = (Words.numerator w : ℤ) ∧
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
  obtain ⟨c, hroot, hlo, hhi, hbalance⟩ :=
    Cycles.RawCycle.exists_nontrivial_strip_of_one_root
      w hw hletters hD hdiv hnontrivial
  have hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0 := by
    intro i hi
    have hmem : w[i]'hi ∈ w := List.getElem_mem hi
    have he : 0 < w[i]'hi := hletters _ hmem
    have he' : 0 < w.getD i 0 := by
      simpa only [List.getElem_eq_getD (0 : Nat)] using he
    exact Nat.succ_le_of_lt he'
  exact ⟨c, hroot, hlo, hhi, hbalance,
    endpointOfNontrivialPositiveRawCycle c hw hroot hpos⟩

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.endpointOfNontrivialOneRootDivisor

/-!
LEAN02 LARCH2/02: original binary positive integer source, already physically
rooted at its first odd step, transfers to the checked same-witness quotient
endpoint. The Cycles binary compression constructs d from the actual source
binary path: no new path or unrelated determinant quotient root is substituted.
Full arbitrary-phase source rerooting and least-period interpretation remain
separate source-side obligations.
-/

namespace CollatzCandidates.EndpointArithmetic

open ProfileKernel QuotientArithmetic

/-- Consume the physical binary source's own compressed raw cycle. The
returned d is constructed by decomposing c.path, and d.root = c.root is kept
in the exported witnesses. Binary length equals its exponent sum, and binary
one-count equals compressed word length, without a least-period conclusion.
Both the chosen cut and the quotient endpoint belong to this same d. -/
theorem endpointOfPhysicalBinaryCycleAtOddStart
    {bs : List Bool}
    (c : Cycles.BinaryCycle (true :: bs))
    (hroot : 1 < c.root) :
    ∃ (w : Words.ExponentWord) (d : Cycles.RawCycle w),
      w ≠ [] ∧
      (∀ e ∈ w, 0 < e) ∧
      Cycles.expandBinary w = true :: bs ∧
      Words.totalExponent w = (true :: bs).length ∧
      w.length = (true :: bs).count true ∧
      d.root = c.root ∧
      1 < d.root ∧ 0 < Cycles.determinant w ∧
      w.length < Words.totalExponent w ∧
      Words.totalExponent w < 2 * w.length ∧
      Cycles.determinant w * d.root = (Words.numerator w : Int) ∧
      ∃ (s : Nat) (y : Int) (d' : Cycles.RawCycle (w.rotate s))
        (X : Nat),
        s < w.length ∧ 0 < y ∧
        Cycles.Path (w.take s) d.root y ∧ d'.root = y ∧
        (X : Int) = y ∧ X = d'.root.toNat ∧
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
  obtain ⟨w, d, hw, hletters, hbinary, hsum, hcount,
      hsameroot, hgt, hD, hlo, hhi⟩ :=
    Cycles.BinaryCycle.toNontrivialRaw_of_odd_start c hroot
  have hbalance : Cycles.determinant w * d.root =
      (Words.numerator w : Int) := d.balance
  have hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0 := by
    intro i hi
    have hmem : w[i]'hi ∈ w := List.getElem_mem hi
    have he : 0 < w[i]'hi := hletters _ hmem
    have he' : 0 < w.getD i 0 := by
      simpa only [List.getElem_eq_getD (0 : Nat)] using he
    exact Nat.succ_le_of_lt he'
  refine ⟨w, d, hw, hletters, hbinary, hsum, hcount, hsameroot,
    hgt, hD, hlo, hhi, hbalance, ?_⟩
  exact endpointOfNontrivialPositiveRawCycle d hw hgt hpos

end CollatzCandidates.EndpointArithmetic

#print axioms CollatzCandidates.EndpointArithmetic.endpointOfPhysicalBinaryCycleAtOddStart
