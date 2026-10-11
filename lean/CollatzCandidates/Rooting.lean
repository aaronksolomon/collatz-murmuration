import CollatzCandidates.Cycles
import Mathlib.Data.Finset.Max
import Lean.Elab.Tactic.Omega
import Mathlib.Tactic.Ring

/-!
# Root selection from a cyclic exponent word

LEAN01 LCYCLE1 candidate. This first layer constructs a maximizing cut on the
actual finite chronological word, allowing ties. It does not assume a legal
profile or import Profiles. The prefix legality bridge is a further obligation.
-/

namespace CollatzCandidates
namespace Rooting

open Words

/-- Signed walk deviation; signed arithmetic avoids truncated subtraction. -/
def walk (w : ExponentWord) (j : ℕ) : ℤ :=
  (w.length : ℤ) * (prefixExponent w j : ℤ) -
    (totalExponent w : ℤ) * (j : ℤ)

@[simp] theorem walk_zero (w : ExponentWord) : walk w 0 = 0 := by
  simp [walk, prefixExponent_zero]

@[simp] theorem walk_length (w : ExponentWord) : walk w w.length = 0 := by
  simp [walk, prefixExponent_length]
  ring


/-- Prefix exponent for a short prefix of the first summand. -/
theorem prefixExponent_append_short (a b : ExponentWord) (t : ℕ)
    (ht : t ≤ a.length) :
    prefixExponent (a ++ b) t = prefixExponent a t := by
  simp [prefixExponent, List.take_append_of_le_length ht]

/-- Prefix exponent after the entire first chronological summand. -/
theorem prefixExponent_append_shift (a b : ExponentWord) (t : ℕ) :
    prefixExponent (a ++ b) (a.length + t) =
      totalExponent a + prefixExponent b t := by
  simp [prefixExponent, List.take_append, totalExponent_append]

/-- Every nonempty word has a chosen maximizing cut among its actual phases.
This includes equal maxima; no uniqueness or numerical state minimum is used. -/
theorem exists_max_walk (w : ExponentWord) (hw : w ≠ []) :
    ∃ s : ℕ, s < w.length ∧
      ∀ j : ℕ, j < w.length → walk w j ≤ walk w s := by
  have hlen : 0 < w.length := by
    cases w with
    | nil => contradiction
    | cons a as => simp
  have hnon : (Finset.range w.length).Nonempty :=
    ⟨0, Finset.mem_range.mpr hlen⟩
  obtain ⟨s, hs, hmax⟩ :=
    Finset.exists_max_image (Finset.range w.length) (walk w) hnon
  exact ⟨s, Finset.mem_range.mp hs, fun j hj =>
    hmax j (Finset.mem_range.mpr hj)⟩

/-- The walk's closing endpoint also lies below a chosen phase maximum. -/
theorem exists_max_walk_closed (w : ExponentWord) (hw : w ≠ []) :
    ∃ s : ℕ, s < w.length ∧
      ∀ j : ℕ, j ≤ w.length → walk w j ≤ walk w s := by
  obtain ⟨s, hs, hmax⟩ := exists_max_walk w hw
  refine ⟨s, hs, ?_⟩
  intro j hj
  by_cases hj' : j < w.length
  · exact hmax j hj'
  · have hjEq : j = w.length := by omega
    rw [hjEq, walk_length]
    have hzero : walk w 0 ≤ walk w s := hmax 0 (by omega)
    simpa using hzero

end Rooting
end CollatzCandidates
