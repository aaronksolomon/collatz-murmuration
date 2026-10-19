import CollatzCandidates.Cycles
import Mathlib.Data.Finset.Max
import Lean.Elab.Tactic.Omega
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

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
  have htake : a.take (a.length + t) = a :=
    List.take_of_length_le (by omega)
  simp [prefixExponent, List.take_append, totalExponent_append, htake]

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


/-!
## Canonical-root legality (source-only candidate)

Only finite-list algebra and the maximizing walk are used here; there is
no Profiles import and no state-minimum, primitivity, or extra cycle field.
This source has not been compiled; retain the last passing commit until LCR1
records the next cloud-check allowance.
-/

/-- In a chosen split `w=a++b`, a maximal walk at the splitting point forces
every prefix of `b++a` below the mean-slope floor. -/
theorem legal_cut_of_max_split (a b : ExponentWord)
    (hu : 0 < (a ++ b).length)
    (hmax : ∀ j : ℕ, j ≤ (a ++ b).length →
      walk (a ++ b) j ≤ walk (a ++ b) a.length) :
    ∀ t : ℕ, t ≤ (b ++ a).length →
      prefixExponent (b ++ a) t ≤
        t * totalExponent (b ++ a) / (b ++ a).length := by
  intro t ht
  have hlen : (b ++ a).length = (a ++ b).length := by
    simp [Nat.add_comm]
  have htotal : totalExponent (b ++ a) = totalExponent (a ++ b) := by
    simp [totalExponent_append, Nat.add_comm]
  have hlenpos : 0 < (b ++ a).length := by omega
  have hstart : prefixExponent (a ++ b) a.length = totalExponent a := by
    rw [prefixExponent_append_short a b a.length (by omega)]
    exact prefixExponent_length a
  have hZ : (prefixExponent (b ++ a) t : ℤ) *
      ((b ++ a).length : ℤ) ≤
      (t : ℤ) * (totalExponent (b ++ a) : ℤ) := by
    by_cases hsmall : t ≤ b.length
    · have hlarge : a.length + t ≤ (a ++ b).length := by
        simp only [List.length_append]
        omega
      have hbound := hmax (a.length + t) hlarge
      dsimp [walk] at hbound
      rw [prefixExponent_append_shift a b t, hstart] at hbound
      have hshort := prefixExponent_append_short b a t hsmall
      rw [hshort, hlen, htotal]
      simp only [Int.natCast_add] at hbound
      nlinarith only [hbound]
    · let r := t - b.length
      have htsum : t = b.length + r := by
        dsimp [r]
        omega
      have hrle : r ≤ a.length := by
        simp only [List.length_append] at ht
        dsimp [r]
        omega
      have hrange : r ≤ (a ++ b).length := by
        simp only [List.length_append]
        omega
      have hbound := hmax r hrange
      dsimp [walk] at hbound
      rw [prefixExponent_append_short a b r hrle, hstart] at hbound
      rw [htsum, prefixExponent_append_shift b a r, hlen, htotal]
      simp only [List.length_append, totalExponent_append,
        Int.natCast_add] at hbound ⊢
      nlinarith only [hbound]
  have hN : prefixExponent (b ++ a) t * (b ++ a).length ≤
      t * totalExponent (b ++ a) := by
    apply Int.ofNat_le.mp
    simpa only [Int.natCast_mul] using hZ
  exact (Nat.le_div_iff_mul_le hlenpos).2 hN

/-- Every nonempty chronological word has a canonical maximum-walk cut.
The witness is an actual rotation index; tied maxima remain legal. -/
theorem exists_legal_rotation (w : ExponentWord) (hw : w ≠ []) :
    ∃ s : ℕ, s < w.length ∧
      ∀ t : ℕ, t ≤ w.length →
        prefixExponent (w.rotate s) t ≤
          t * totalExponent w / w.length := by
  obtain ⟨s, hs, hmax⟩ := exists_max_walk_closed w hw
  let a := w.take s
  let b := w.drop s
  have hword : a ++ b = w := by
    simp only [a, b, List.take_append_drop]
  have halen : a.length = s := by
    dsimp [a]
    exact List.length_take_of_le (Nat.le_of_lt hs)
  have hu : 0 < (a ++ b).length := by
    have hwn : 0 < w.length := by
      cases w with
      | nil => contradiction
      | cons _ _ => simp
    simpa [hword] using hwn
  have hsmax : ∀ j : ℕ, j ≤ (a ++ b).length →
      walk (a ++ b) j ≤ walk (a ++ b) a.length := by
    intro j hj
    have hjw : j ≤ w.length := by simpa [hword] using hj
    simpa [hword, halen] using hmax j hjw
  have hcut := legal_cut_of_max_split a b hu hsmax
  have hrotation : w.rotate s = b ++ a := by
    simpa [a, b] using
      (List.rotate_eq_drop_append_take (l := w) (n := s)
        (Nat.le_of_lt hs))
  have hlength : (b ++ a).length = w.length := by
    rw [← hword]
    simp only [List.length_append]
    omega
  have hexponent : totalExponent (b ++ a) = totalExponent w := by
    rw [← hword]
    simp only [totalExponent_append]
    omega
  refine ⟨s, hs, ?_⟩
  intro t ht
  have ht' : t ≤ (b ++ a).length := by omega
  simpa only [hrotation, hlength, hexponent] using hcut t ht'

/-- The selected cut and literal physical state belong to the SAME raw cycle.
No legality field was inserted into the RawCycle constructor. -/
theorem rawCycle_exists_legal_rotation {w : ExponentWord}
    (c : Cycles.RawCycle w) (hw : w ≠ []) :
    ∃ (s : ℕ) (hs : s < w.length)
      (y : ℤ) (c' : Cycles.RawCycle (w.rotate s)),
      Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧
      (∀ t : ℕ, t ≤ w.length →
        prefixExponent (w.rotate s) t ≤
          t * totalExponent w / w.length) := by
  obtain ⟨s, hs, hcut⟩ := exists_legal_rotation w hw
  obtain ⟨y, c', hpath, hroot⟩ :=
    c.rotateAt s (Nat.le_of_lt hs)
  exact ⟨s, hs, y, c', hpath, hroot, hcut⟩


/-- The same selected rotation/root is positive when the original actual
nonempty raw cycle has positive signed determinant. Positivity is proved from
the path's affine balance and numerator, not inserted as a RawCycle premise. -/
theorem rawCycle_exists_positive_legal_rotation {w : ExponentWord}
    (c : Cycles.RawCycle w) (hw : w ≠ [])
    (hD : 0 < Cycles.determinant w) :
    ∃ (s : ℕ) (hs : s < w.length)
      (y : ℤ) (c' : Cycles.RawCycle (w.rotate s)),
      0 < y ∧ Cycles.Path (w.take s) c.root y ∧ c'.root = y ∧
      (∀ t : ℕ, t ≤ w.length →
        prefixExponent (w.rotate s) t ≤
          t * totalExponent w / w.length) := by
  obtain ⟨s, hs, y, c', hpath, hroot, hcut⟩ :=
    rawCycle_exists_legal_rotation c hw
  have hwrot : w.rotate s ≠ [] := by
    intro hnil
    have hlen : (w.rotate s).length = w.length :=
      List.length_rotate w s
    rw [hnil] at hlen
    cases w with
    | nil => exact hw rfl
    | cons _ _ => simp at hlen
  have hdrot : 0 < Cycles.determinant (w.rotate s) := by
    rwa [Cycles.determinant_rotate w s (Nat.le_of_lt hs)]
  have hy : 0 < y := by
    rw [← hroot]
    exact c'.root_positive hwrot hdrot
  exact ⟨s, hs, y, c', hy, hpath, hroot, hcut⟩

end Rooting
end CollatzCandidates

/-! LCYCLE1/07 compiler request only; printed output must be inspected separately. -/
#print axioms CollatzCandidates.Rooting.prefixExponent_append_shift
#print axioms CollatzCandidates.Rooting.legal_cut_of_max_split
#print axioms CollatzCandidates.Rooting.exists_legal_rotation
#print axioms CollatzCandidates.Rooting.rawCycle_exists_legal_rotation
#print axioms CollatzCandidates.Rooting.rawCycle_exists_positive_legal_rotation
