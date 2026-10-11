import CollatzCandidates.Quotient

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
