import CollatzCandidates.Words
import Lean.Elab.Tactic.Omega
import Mathlib.Tactic.Ring
import Mathlib.Data.List.Rotate

/-!
# Cyclic odd-step recurrence: raw signed carrier

LEAN01 LCYCLE1 candidate. The carrier contains actual chronological equations,
not an assumed affine closure, root divisibility, legal profile or least period.
The length-zero path is intentionally available, but positive-length cyclic
realization is a separate task. Signed states permit the fixed point -1.

Source: CC-R1--R7a, IAQH common context, CR13-T1, and LEAN01 direction.
The only numeral is Words.numerator, imported at the pinned Words revision.
-/

namespace CollatzCandidates
namespace Cycles

open Words

/-- Signed determinant. It is not truncated natural subtraction. -/
def determinant (w : ExponentWord) : ℤ :=
  (2 : ℤ) ^ totalExponent w - (3 : ℤ) ^ w.length

/-- A literal path consisting only of chronological odd-step equations.
No legality, integrality conclusion, sign or valuation is assumed. -/
inductive Path : ExponentWord → ℤ → ℤ → Prop
  | nil (x : ℤ) : Path [] x x
  | cons {w : ExponentWord} {e : ℕ} {x y z : ℤ}
      (first : (2 : ℤ) ^ e * y = 3 * x + 1)
      (rest : Path w y z) : Path (e :: w) x z

/-- Composition uses the same root and intermediate state. -/
theorem Path.append {a b : ExponentWord} {x y z : ℤ}
    (h : Path a x y) (k : Path b y z) : Path (a ++ b) x z := by
  induction h generalizing b z with
  | nil x => simpa using k
  | @cons w e x y m he htail ih =>
      exact Path.cons he (ih k)

/-- Splitting an actual path produces the actual intermediate state. -/
theorem Path.split {a b : ExponentWord} {x z : ℤ}
    (h : Path (a ++ b) x z) :
    ∃ y : ℤ, Path a x y ∧ Path b y z := by
  induction a generalizing x with
  | nil =>
      exact ⟨x, Path.nil x, by simpa using h⟩
  | cons e a ih =>
      cases h with
      | @cons _ _ _ y _ first rest =>
          obtain ⟨m, hp, hq⟩ := ih rest
          exact ⟨m, Path.cons first hp, hq⟩

/-- The source affine composition, proved from raw edge equations. -/
theorem Path.balance {w : ExponentWord} {x y : ℤ}
    (h : Path w x y) :
    (2 : ℤ) ^ totalExponent w * y =
      (3 : ℤ) ^ w.length * x + (numerator w : ℤ) := by
  induction h with
  | nil x => simp [totalExponent, numerator]
  | @cons w e x m y first rest ih =>
      have hnum : (numerator (e :: w) : ℤ) =
          (3 : ℤ) ^ w.length + (2 : ℤ) ^ e * (numerator w : ℤ) := by
        simp [numerator_cons]
      change (2 : ℤ) ^ (e + totalExponent w) * y =
        (3 : ℤ) ^ (w.length + 1) * x + (numerator (e :: w) : ℤ)
      rw [hnum, pow_add, pow_succ]
      calc
        (2 : ℤ) ^ e * (2 : ℤ) ^ totalExponent w * y =
            (2 : ℤ) ^ e * ((2 : ℤ) ^ totalExponent w * y) := by ring
        _ = (2 : ℤ) ^ e * ((3 : ℤ) ^ w.length * m + (numerator w : ℤ)) := by rw [ih]
        _ = (3 : ℤ) ^ w.length * ((2 : ℤ) ^ e * m) +
            (2 : ℤ) ^ e * (numerator w : ℤ) := by ring
        _ = (3 : ℤ) ^ w.length * (3 * x + 1) +
            (2 : ℤ) ^ e * (numerator w : ℤ) := by rw [first]
        _ = (3 : ℤ) ^ w.length * 3 * x +
            ((3 : ℤ) ^ w.length + (2 : ℤ) ^ e * (numerator w : ℤ)) := by ring


/-- Cast signed affine composition to nonnegative roots/endpoints. The state
equality is transported from the ACTUAL path, not constructed by quotient. -/
theorem Path.balanceNat {w : ExponentWord} {X Y : ℕ}
    (h : Path w (X : ℤ) (Y : ℤ)) :
    (2 : ℕ) ^ totalExponent w * Y =
      (3 : ℕ) ^ w.length * X + numerator w := by
  have hc : (((2 : ℕ) ^ totalExponent w * Y : ℕ) : ℤ) =
      (((3 : ℕ) ^ w.length * X + numerator w : ℕ) : ℤ) := by
    simpa using h.balance
  exact Int.ofNat.inj hc

/-- A rooted raw cycle is a closed path. It has no derived facts as fields. -/
structure RawCycle (w : ExponentWord) where
  root : ℤ
  path : Path w root root

/-- Affine closure holds for the supplied physical root, not another witness. -/
theorem RawCycle.balance {w : ExponentWord} (c : RawCycle w) :
    determinant w * c.root = (numerator w : ℤ) := by
  have h := c.path.balance
  dsimp [determinant]
  rw [sub_mul]
  omega


/-- Nat composition at this literal raw-cycle root when the root is specified
to be a Nat. The source root is retained, not reselected. -/
theorem RawCycle.balanceNat {w : ExponentWord} (c : RawCycle w)
    (X : ℕ) (hX : c.root = (X : ℤ)) :
    (2 : ℕ) ^ totalExponent w * X =
      (3 : ℕ) ^ w.length * X + numerator w := by
  have hpath : Path w (X : ℤ) (X : ℤ) := by
    simpa only [hX] using c.path
  exact hpath.balanceNat

/-- One root of a raw integer cycle satisfies the numerator divisor criterion. -/
theorem RawCycle.oneRootNecessary {w : ExponentWord} (c : RawCycle w) :
    determinant w ∣ (numerator w : ℤ) := by
  exact ⟨c.root, c.balance.symm⟩

/-- Reroot a genuine path at a specified split; the cyclic root is the SAME
intermediate state in the original path. -/
theorem RawCycle.rotateAt {w : ExponentWord} (c : RawCycle w)
    (s : ℕ) (hs : s ≤ w.length) :
    ∃ (y : ℤ) (c' : RawCycle (w.rotate s)),
      Path (w.take s) c.root y ∧ c'.root = y := by
  have hp : Path (w.take s ++ w.drop s) c.root c.root := by
    simpa [List.take_append_drop] using c.path
  obtain ⟨y, first, second⟩ := Path.split hp
  have hc : Path (w.rotate s) y y := by
    rw [List.rotate_eq_drop_append_take hs]
    exact second.append first
  exact ⟨y, ⟨y, hc⟩, first, rfl⟩

end Cycles
end CollatzCandidates
