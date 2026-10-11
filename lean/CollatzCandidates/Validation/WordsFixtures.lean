import CollatzCandidates.Words
import Mathlib.Data.Int.Basic

/-!
# LEAN01 adversarial word and scalar fixtures

Candidate validation only, authored by LCHECK1.  Dependency: Words r2,
commit 80216a2640d5183ed1136231342f23c7b6c42f6b,
blob f2d07fd4baa8c4f7acb49f2dfde7f375f88ee478.

No compilation, axiom audit or replay is claimed for this remote delivery.
The word examples exercise the actual shared definition.  The final scalar
examples document domain boundaries; they do not test a missing cycle/path
adapter, supply a nontrivial positive integer cycle, or establish source coverage.
-/

namespace CollatzCandidates.Validation.WordsFixtures

open CollatzCandidates.Words

-- Generic empty-word convention, separate from positive-length cyclic uniqueness.
example : numerator [] = 0 := rfl
example : totalExponent [] = 0 := rfl
example (x : Nat) : affineNumerator [] x = x := by
  simp [affineNumerator, numerator]

-- Chronology is observable and the final exponent does not enter its own term.
example : numerator [1, 2] = 5 := by decide
example : numerator [2, 1] = 7 := by decide
example : numerator [1, 2] ≠ numerator [2, 1] := by decide
example : numerator ([1, 2] ++ [3]) = 23 := by decide
example : numerator ([1, 2] ++ [3]) =
    3 * numerator [1, 2] + 2 ^ totalExponent [1, 2] :=
  numerator_append_singleton [1, 2] 3

-- The carrier permits zero letters; physical consumers impose positivity.
example : numerator [0] = 1 := by decide
example : prefixExponent [1, 2, 2] 2 = 3 := by decide

-- A legal rational row: divisor a=1 and exact gcd a=2 reconstruct this same word.
example : totalExponent [1, 1, 3] = 5 := by decide
example : numerator [1, 1, 3] = 19 := by decide
example : ¬ (5 : Nat) ∣ numerator [1, 1, 3] := by decide
example : numerator [1, 2, 2] = 23 := by decide
example : numerator [1, 1, 3] + 4 = numerator [1, 2, 2] := by decide

-- Rotating the word changes its rooted numerator; the state must rotate too.
example : numerator [2, 1, 2] = 29 := by decide
example : numerator [2, 1, 2] ≠ numerator [1, 2, 2] := by decide

-- Tied legal cuts can have different rational roots.  Legality is reviewed in prose.
example : numerator [1, 1, 3, 1, 2, 2] = 1249 := by decide
example : numerator [1, 2, 2, 1, 1, 3] = 1229 := by decide
example : numerator [1, 2, 2, 1, 1, 3] < numerator [1, 1, 3, 1, 2, 2] := by decide

-- Common Mersenne content need not give integral endpoint attainment.
example : numerator [1, 1, 1, 1, 1, 5] = 665 := by decide
example : (5 : Nat) ∣ numerator [1, 1, 1, 1, 1, 5] := by decide
example : ¬ (295 : Nat) ∣ numerator [1, 1, 1, 1, 1, 5] := by decide

-- Scalar boundary fixtures, not assertions about an unimplemented cycle record.
example : (2 : Int) ^ 1 * (-1) = 3 * (-1) + 1 := by decide
example : (2 : Int) ^ 2 * 1 = 3 * 1 + 1 := by decide
example : numerator [2, 2] = 7 := by decide
example : ((2 : Int) ^ totalExponent [2, 2] - 3 ^ ([2, 2] : List Nat).length) = 7 := by decide

-- Incoming [1] ending at 5 has oldest predecessor 3, divisible by three.
example : (2 : Int) ^ 1 * 5 = 3 * 3 + 1 := by decide
example : (3 : Nat) ∣ 3 := by decide

-- An integral edge alone cannot certify the exact exponent: its successor is even.
example : (2 : Int) ^ 1 * 2 = 3 * 1 + 1 := by decide
example : (2 : Nat) ∣ 2 := by decide

end CollatzCandidates.Validation.WordsFixtures
