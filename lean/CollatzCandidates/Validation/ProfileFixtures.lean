import CollatzCandidates.Endpoint

/-!
# LCHECK1 actual profile and endpoint fixtures

Candidate validation, authored within LCHECK1. STATUS: UNCOMPILED.
No Lean execution, axiom audit, replay, independent acceptance or adoption.
These fixtures do not clear the board's independent LWORD1 review gate.

Exact candidate dependency blobs:
Profiles: 87e70baed4560194c52d49721c6543741245cac3
Quotient: ff8a695b8ea557c8c0341b09fcb43d475bcadaa4
Endpoint: e70f2df17436b828dcab348aadcb9ecfa5e4000d
Words r2: f2d07fd4baa8c4f7acb49f2dfde7f375f88ee478
Words commit: 80216a2640d5183ed1136231342f23c7b6c42f6b
The Words r2 author correction from bare `pow_add` to `Nat.pow_add` remains
pending. Its future corrected bytes and the full import chain need a build.

Source baseline: 02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf;
IAQH source blob: 85598188154b393be9d1f909d176c4260e6ef9f8.
The first three rows are legal positive rational profiles in C1, not assumed
integer cycles. The final trivial fixture deliberately lies outside C1.
-/

namespace CollatzCandidates.Validation.ProfileFixtures

open ProfileKernel QuotientArithmetic EndpointArithmetic

def bumpHeight (t : Nat) : Nat := if t = 2 then 1 else 0
abbrev flatHeight : Nat → Nat := fun _ => 0

theorem bumpHeightLegal : HeightLegal 3 (floorC 3 2) bumpHeight := by
  refine ⟨by decide, by decide, ?_⟩
  intro t ht
  have hcases : t = 0 ∨ t = 1 ∨ t = 2 := by omega
  rcases hcases with rfl | rfl | rfl <;> decide

-- Divisor a=1, u=3, k=2: reconstructed gaps have exact gcd 2.
example : DivisorWordLegal 3 1 2 (wordFromHeight 3 1 2 bumpHeight) :=
  wordFromHeight_legal (by decide) (by decide) bumpHeightLegal

example : wordFromHeight 3 1 2 bumpHeight = [1, 1, 3] := by decide
example : weightedMass 3 1 2 bumpHeight = 4 := by decide
example : baselineNumerator 3 1 2 = 23 := by decide
example : Words.numerator (wordFromHeight 3 1 2 bumpHeight) = 19 := by decide
example : positiveDeterminant 3 1 2 = 5 := by decide
example : coefficientGcd
    ((wordFromHeight 3 1 2 bumpHeight).map (fun e => e - 1)) = 2 := by decide

example : Words.numerator (wordFromHeight 3 1 2 bumpHeight) +
    (2 ^ 1 - 1) * weightedMass 3 1 2 bumpHeight = baselineNumerator 3 1 2 :=
  profileMassBalance (by decide) bumpHeightLegal

theorem bumpNotDivisible :
    ¬ (5 : Nat) ∣ Words.numerator (wordFromHeight 3 1 2 bumpHeight) := by decide

-- This conclusion uses the actual profile endpoint equivalence, not only 5 ∤ 19.
theorem bumpNoPositiveEndpoint :
    ¬ ∃ X : Nat, 0 < X ∧ reducedEndpoint 3 1 2 5 bumpHeight X := by
  intro h
  apply bumpNotDivisible
  exact (positiveProfileEndpointIff
    (u := 3) (a := 1) (k := 2) (D := 5) (H := bumpHeight)
    (by decide) bumpHeightLegal (by decide) (by decide)).mpr h

-- Exact a=2 changes k to 1 and H to zero, while recovering the same word.
example : HeightLegal 3 (floorC 3 1) flatHeight := zeroHeight_legal 3 1
example : wordFromHeight 3 2 1 flatHeight = [1, 1, 3] := by decide
example : wordFromHeight 3 2 1 flatHeight =
    wordFromHeight 3 1 2 bumpHeight := by decide
example : weightedMass 3 2 1 flatHeight = 0 := weightedMass_zeroHeight 3 2 1
example : baselineNumerator 3 2 1 = 19 := by decide
example : coefficientGcd
    ((wordFromHeight 3 2 1 flatHeight).map (fun e => e - 1)) = 2 :=
  (wordFromHeight_exactGapGcd_iff 3 2 1 flatHeight (by decide)).mpr (by decide)

-- H_2=0 is a quotient height; the ordinary height at this same index is 1.
theorem exactScaleOrdinaryHeight :
    floorM 3 2 1 2 - Words.prefixExponent (wordFromHeight 3 2 1 flatHeight) 2 = 1 := by
  have hw : DivisorWordLegal 3 2 1 (wordFromHeight 3 2 1 flatHeight) :=
    wordFromHeight_legal (by decide) (by decide) (zeroHeight_legal 3 1)
  rw [wordHeight_ordinary (by decide) (by decide) hw 2 (by decide)]
  decide

-- Common content C=5 is automatic for u=6, a=4, k=1; it is not endpoint attainment.
example : wordFromHeight 6 4 1 flatHeight = [1, 1, 1, 1, 1, 5] := by decide
example : Words.numerator (wordFromHeight 6 4 1 flatHeight) = 665 := by decide
example : positiveDeterminant 6 4 1 = 295 := by decide
example : Nat.gcd (positiveDeterminant 6 4 1) (2 ^ 4 - 1) = 5 := by decide

theorem commonContentDivides :
    (5 : Nat) ∣ Words.numerator (wordFromHeight 6 4 1 flatHeight) := by
  have hc := profileGcdContent
    (u := 6) (a := 4) (k := 1) (D := 295) (H := flatHeight)
    (by decide) (zeroHeight_legal 6 1) (by decide)
  have hg : Nat.gcd 295 (2 ^ 4 - 1) = 5 := by decide
  rw [hg] at hc
  exact hc

example : ¬ (295 : Nat) ∣ Words.numerator (wordFromHeight 6 4 1 flatHeight) := by
  decide

-- General endpoint arithmetic at the trivial word [2], with D=C=D_*=1.
-- Here a*k=u=1, so the strict C1 strip a*k<u fails. This is NOT a C1 witness.
example : ¬ ((1 : Nat) * 1 < 1) := by decide
example : wordFromHeight 1 1 1 flatHeight = [2] := by decide
example : positiveDeterminant 1 1 1 = 1 := by decide
example : positiveDeterminant 1 1 1 /
    Nat.gcd (positiveDeterminant 1 1 1) (2 ^ 1 - 1) = 1 := by decide

theorem unitEndpointAtOne : reducedEndpoint 1 1 1 1 flatHeight 1 := by
  exact (profileEndpointIff
    (u := 1) (a := 1) (k := 1) (D := 1) (H := flatHeight)
    (by decide) (zeroHeight_legal 1 1) (by decide) (by decide) 1).mp (by decide)

example : ∃ X : Nat, 0 < X ∧ reducedEndpoint 1 1 1 1 flatHeight X :=
  ⟨1, by decide, unitEndpointAtOne⟩

end CollatzCandidates.Validation.ProfileFixtures
