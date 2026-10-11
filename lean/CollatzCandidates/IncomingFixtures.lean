import CollatzCandidates.Incoming

/-!
Small exact source-domain fixtures for the incoming consumer. These are
authored validation declarations awaiting the same bounded local checks as the
main candidate. They are not a search, a cycle certificate, or a replacement
for LCHECK1's independent acceptance checks.
-/

namespace CollatzCandidates
namespace IncomingFixtures

open Words Incoming

/-- Modulus one admits a three-divisible terminal at length zero. -/
theorem empty_congruence : Congruent [] 3 := by unfold Congruent; decide

theorem empty_path : Path [] 3 3 := Path.nil 3 (by unfold PositiveOdd; decide)

/-- The oldest predecessor is allowed to be divisible by three. -/
theorem oldest_three : Path [1] 3 5 :=
  Path.snoc (Path.nil 3 (by unfold PositiveOdd; decide)) (by decide : 0 < 1)
    (by unfold PositiveOdd; decide : PositiveOdd 5) (by decide : 3 * 3 + 1 = 2 ^ 1 * 5)

/-- An unequal-letter chronology fixture: 3 -> 5 -> 1. -/
theorem chronological_path : Path [1, 4] 3 1 :=
  Path.snoc oldest_three (by decide : 0 < 4)
    (by unfold PositiveOdd; decide : PositiveOdd 1) (by decide : 3 * 5 + 1 = 2 ^ 4 * 1)

theorem chronological_congruence : Congruent [1, 4] 1 := by unfold Congruent; decide

theorem reversed_word_rejected : ¬ Congruent [4, 1] 1 := by unfold Congruent; decide

/-- Repeated states are permitted in finite histories. -/
theorem repeated_path : Path [2, 2] 1 1 := by
  have hone : Path [2] 1 1 :=
    Path.snoc (Path.nil 1 (by unfold PositiveOdd; decide)) (by decide : 0 < 2)
      (by unfold PositiveOdd; decide : PositiveOdd 1) (by decide : 3 * 1 + 1 = 2 ^ 2 * 1)
  exact Path.snoc hone (by decide : 0 < 2)
    (by unfold PositiveOdd; decide : PositiveOdd 1) (by decide : 3 * 1 + 1 = 2 ^ 2 * 1)

/-- Zero exponents satisfy some aggregate congruences but not the path domain. -/
theorem zero_letter_congruence : Congruent [0] 1 := by unfold Congruent; decide

theorem zero_letter_no_path : ¬ ∃ V, Path [0] V 1 := by
  rintro ⟨V, h⟩
  have hzero : 0 < (0 : ℕ) := h.positive_letters 0 (by simp)
  omega

/-- An even endpoint exposes why oddness is needed for exact exponents. -/
theorem even_terminal_congruence : Congruent [1] 2 := by unfold Congruent; decide

theorem even_terminal_no_odd_path : ¬ ∃ V, Path [1] V 2 := by
  rintro ⟨V, h⟩
  exact (by unfold PositiveOdd; decide : ¬ PositiveOdd 2) h.end_positive

/-- Nat subtraction would produce zero here and an invalid divisibility hit. -/
theorem truncated_subtraction_false_positive :
    3 ^ ([1, 1] : ExponentWord).length ∣
      2 ^ totalExponent [1, 1] * 1 - numerator [1, 1] := by decide

theorem balanced_congruence_rejects : ¬ Congruent [1, 1] 1 := by unfold Congruent; decide

/-- Exercise the actual converse, not just a hand-constructed path. -/
theorem reconstructed_path : ∃ V, Path [1, 4] V 1 :=
  (congruent_iff_exists_path (w := [1, 4]) (X := 1) (by simp [PositiveLetters])
    (by unfold PositiveOdd; decide : PositiveOdd 1)).mp chronological_congruence

theorem exact_last_exponent : 2 ^ 4 ∣ 16 ∧ ¬ 2 ^ 5 ∣ 16 :=
  exact_exponent (e := 4) (Y := 5) (X := 1) (by unfold PositiveOdd; decide : PositiveOdd 1)
    (by decide : 3 * 5 + 1 = 2 ^ 4 * 1)

end IncomingFixtures
end CollatzCandidates
