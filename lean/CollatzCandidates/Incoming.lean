import CollatzCandidates.Words
import Mathlib.Data.List.Induction
import Mathlib.Data.Nat.ModEq
import Lean.Elab.Tactic.Omega

/-!
# Finite incoming positive odd paths

LEAN01 candidate authored by LREUSE1. This file uses the single chronological
word numerator from `CollatzCandidates.Words`; it defines no second numerator.
These are authored proof scripts awaiting elaboration in the authorized local
environment; their presence is not a build, replay, or acceptance receipt.

Source scope: WILLOW03/23 BF54.3, the incoming first congruence of BF54.4 and
its finite local converse; MAPLE03/14 section 2, BR.1/local converse. The word
length is arbitrary, including zero. No outgoing cylinder, root, height, ARR
population, cycle closure or least-period assertion is encoded here.

An incoming word is ordered from the oldest state to the terminal state. The
converse therefore removes its LAST letter. All arithmetic congruences use
`Nat.ModEq`; truncated natural subtraction is never used as a replacement.

Dependency pin and honest local-build/replay status belong to LREUSE1/01.
-/

namespace CollatzCandidates
namespace Incoming

open Words

/-- The local state domain. No condition modulo three is imposed. -/
def PositiveOdd (x : ℕ) : Prop := 0 < x ∧ x % 2 = 1

/-- Positivity is a consumer hypothesis, not part of the generic word carrier. -/
def PositiveLetters (w : ExponentWord) : Prop := ∀ e ∈ w, 0 < e

/-- The inverse-free form of the source incoming congruence.

Multiplication by `2 ^ totalExponent w` is invertible modulo `3 ^ w.length`.
Thus this is the source's `X = 2^(-E) * rho (mod 3^k)` condition. -/
def Congruent (w : ExponentWord) (X : ℕ) : Prop :=
  Nat.ModEq (3 ^ w.length) (2 ^ totalExponent w * X) (numerator w)

/-- A literal chronological positive odd path with the prescribed letters.

Only local edge equations occur in the constructors. The affine balance,
incoming congruence and exact exponent consequences are proved below. The
oldest state may be divisible by three, and states may repeat. -/
inductive Path : ExponentWord → ℕ → ℕ → Prop
  | nil (X : ℕ) (terminal : PositiveOdd X) : Path [] X X
  | snoc {w : ExponentWord} {V Y X e : ℕ}
      (prior : Path w V Y) (letter : 0 < e)
      (terminal : PositiveOdd X) (step : 3 * Y + 1 = 2 ^ e * X) :
      Path (w ++ [e]) V X

theorem Path.start_positive {w : ExponentWord} {V X : ℕ}
    (h : Path w V X) : PositiveOdd V := by
  induction h with
  | nil _ hX => exact hX
  | snoc _ _ _ _ ih => exact ih

theorem Path.end_positive {w : ExponentWord} {V X : ℕ}
    (h : Path w V X) : PositiveOdd X := by
  cases h with
  | nil _ hX => exact hX
  | snoc _ _ hX _ => exact hX

theorem Path.positive_letters {w : ExponentWord} {V X : ℕ}
    (h : Path w V X) : PositiveLetters w := by
  induction h with
  | nil _ _ => simp [PositiveLetters]
  | @snoc w V Y X e hp he hX hs ih =>
      intro a ha
      rcases List.mem_append.mp ha with ha | ha
      · exact ih a ha
      · have : a = e := by simpa using ha
        simpa [this] using he

/-- Actual-edge transfer to the shared word algebra. -/
theorem Path.balance {w : ExponentWord} {V X : ℕ}
    (h : Path w V X) :
    2 ^ totalExponent w * X = 3 ^ w.length * V + numerator w := by
  induction h with
  | nil _ _ => simp
  | @snoc w V Y X e hp he hX hs ih =>
      calc
        2 ^ totalExponent (w ++ [e]) * X =
            2 ^ totalExponent w * (2 ^ e * X) := by
          simp [totalExponent_append, totalExponent, Nat.pow_add, Nat.mul_assoc]
        _ = 2 ^ totalExponent w * (3 * Y + 1) := by rw [hs]
        _ = 3 * (2 ^ totalExponent w * Y) + 2 ^ totalExponent w := by
          simp [Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
        _ = 3 * (3 ^ w.length * V + numerator w) + 2 ^ totalExponent w := by
          rw [ih]
        _ = 3 ^ (w ++ [e]).length * V + numerator (w ++ [e]) := by
          simp [numerator_append_singleton, List.length_append, Nat.pow_succ,
            Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm,
            Nat.add_assoc]

theorem Path.congruent {w : ExponentWord} {V X : ℕ}
    (h : Path w V X) : Congruent w X := by
  unfold Congruent
  rw [h.balance]
  exact Nat.ModEq.modulus_mul_add

/-- A fixed word and terminal state determine the oldest state uniquely. -/
theorem Path.start_unique {w : ExponentWord} {V U X : ℕ}
    (hV : Path w V X) (hU : Path w U X) : V = U := by
  have hmul : 3 ^ w.length * V = 3 ^ w.length * U :=
    Nat.add_right_cancel (hV.balance.symm.trans hU.balance)
  exact Nat.eq_of_mul_eq_mul_left (Nat.pow_pos (by decide : 0 < (3 : ℕ))) hmul

/-- Positivity of the reconstructed oldest state supplies the subtraction
bound AFTER reconstruction. It is not an extra premise of `Congruent`. -/
theorem Path.numerator_lt {w : ExponentWord} {V X : ℕ}
    (h : Path w V X) : numerator w < 2 ^ totalExponent w * X := by
  rw [h.balance]
  have hp : 0 < 3 ^ w.length * V :=
    Nat.mul_pos (Nat.pow_pos (by decide : 0 < (3 : ℕ))) h.start_positive.1
  omega

/-- One inverse step, using the Euclidean quotient rather than Nat subtraction.

Under the congruence the numerator is `3 * Y + 1`, so `Y = (2^e * X)/3`
equals the source's exact integer quotient `(2^e * X - 1)/3`.
The terminal's oddness is needed for exact exponent semantics, but not for
this arithmetic construction of a positive odd predecessor. -/
theorem predecessor_of_congruent (e X : ℕ) (he : 0 < e)
    (hm : Nat.ModEq 3 (2 ^ e * X) 1) :
    ∃ Y : ℕ, PositiveOdd Y ∧ 3 * Y + 1 = 2 ^ e * X := by
  have hm' : (2 ^ e * X) % 3 = 1 := by
    simpa [Nat.ModEq] using hm
  let Y := (2 ^ e * X) / 3
  have hdivision := Nat.mod_add_div (2 ^ e * X) 3
  have hstep : 3 * Y + 1 = 2 ^ e * X := by
    dsimp [Y]
    omega
  have heven : (2 ^ e * X) % 2 = 0 := by
    cases e with
    | zero => omega
    | succ e => simp [Nat.pow_succ, Nat.mul_mod]
  have hYmod : (3 * Y + 1) % 2 = 0 := by
    rw [hstep]
    exact heven
  have hYodd : Y % 2 = 1 := by omega
  exact ⟨Y, ⟨by omega, hYodd⟩, hstep⟩

/-- Strip the last chronological letter and retain the SAME intermediate
integer in the residual prefix congruence. -/
theorem strip_last {w : ExponentWord} {e X : ℕ}
    (he : 0 < e) (h : Congruent (w ++ [e]) X) :
    ∃ Y : ℕ, PositiveOdd Y ∧
      3 * Y + 1 = 2 ^ e * X ∧ Congruent w Y := by
  have hfull : Nat.ModEq (3 * 3 ^ w.length)
      (2 ^ totalExponent w * (2 ^ e * X))
      (3 * numerator w + 2 ^ totalExponent w) := by
    simpa [Congruent, totalExponent_append, totalExponent,
      numerator_append_singleton, List.length_append, Nat.pow_add,
      Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using h
  have hthree := hfull.of_mul_right (3 ^ w.length)
  have hunit : Nat.gcd 3 (2 ^ totalExponent w) = 1 :=
    (show Nat.Coprime 3 2 from by decide).pow_right (totalExponent w)
  have hscaled : Nat.ModEq 3
      (2 ^ totalExponent w * (2 ^ e * X)) (2 ^ totalExponent w * 1) := by
    simpa [Nat.ModEq, Nat.add_mod, Nat.mul_mod] using hthree
  have hlast : Nat.ModEq 3 (2 ^ e * X) 1 :=
    Nat.ModEq.cancel_left_of_coprime hunit hscaled
  obtain ⟨Y, hY, hstep⟩ := predecessor_of_congruent e X he hlast
  have hleft :
      2 ^ totalExponent w * (2 ^ e * X) =
        3 * (2 ^ totalExponent w * Y) + 2 ^ totalExponent w := by
    rw [← hstep]
    simp only [Nat.mul_add, Nat.mul_one]
    ac_rfl
  have hsubstituted : Nat.ModEq (3 * 3 ^ w.length)
      (3 * (2 ^ totalExponent w * Y) + 2 ^ totalExponent w)
      (3 * numerator w + 2 ^ totalExponent w) := by
    rw [hleft] at hfull
    exact hfull
  have hcancel : Nat.ModEq (3 * 3 ^ w.length)
      (3 * (2 ^ totalExponent w * Y)) (3 * numerator w) :=
    Nat.ModEq.add_right_cancel' (2 ^ totalExponent w) hsubstituted
  have hprefix : Congruent w Y :=
    Nat.ModEq.mul_left_cancel' (by decide : (3 : ℕ) ≠ 0) hcancel
  exact ⟨Y, hY, hstep, hprefix⟩

/-- Generic incoming local converse. No cycle/root/height premise is used. -/
theorem exists_path_of_congruent (w : ExponentWord) :
    ∀ X : ℕ, PositiveLetters w → PositiveOdd X → Congruent w X →
      ∃ V : ℕ, Path w V X := by
  refine List.reverseRecOn (motive := fun w =>
    ∀ X : ℕ, PositiveLetters w → PositiveOdd X → Congruent w X →
      ∃ V : ℕ, Path w V X) w ?_ ?_
  · intro X hw hX h
    exact ⟨X, Path.nil X hX⟩
  · intro w e ih X hw hX h
    have he : 0 < e := hw e (List.mem_append.mpr (Or.inr (by simp)))
    have hpw : PositiveLetters w := fun a ha =>
      hw a (List.mem_append.mpr (Or.inl ha))
    obtain ⟨Y, hY, hstep, hprefix⟩ := strip_last he h
    obtain ⟨V, hpath⟩ := ih Y hpw hY hprefix
    exact ⟨V, Path.snoc hpath he hX hstep⟩

/-- BF54.4 incoming congruence and finite positive-odd path equivalence,
generalized from 54 to arbitrary length, with length zero included. -/
theorem congruent_iff_exists_path {w : ExponentWord} {X : ℕ}
    (hw : PositiveLetters w) (hX : PositiveOdd X) :
    Congruent w X ↔ ∃ V : ℕ, Path w V X := by
  constructor
  · exact exists_path_of_congruent w X hw hX
  · rintro ⟨V, hpath⟩
    exact hpath.congruent

/-- Exponent exactness, expressed without a valuation library.

An odd successor means the cleared step is divisible by `2^e` and not by
`2^(e+1)`. This is the usual exact two-adic exponent condition. -/
theorem exact_exponent {e Y X : ℕ} (hX : PositiveOdd X)
    (hstep : 3 * Y + 1 = 2 ^ e * X) :
    2 ^ e ∣ 3 * Y + 1 ∧ ¬ 2 ^ (e + 1) ∣ 3 * Y + 1 := by
  constructor
  · exact ⟨X, hstep⟩
  · rintro ⟨q, hq⟩
    have hmul : 2 ^ e * X = 2 ^ e * (2 * q) := by
      calc
        2 ^ e * X = 3 * Y + 1 := hstep.symm
        _ = 2 ^ (e + 1) * q := hq
        _ = 2 ^ e * (2 * q) := by rw [Nat.pow_succ, Nat.mul_assoc]
    have hx : X = 2 * q :=
      Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos e) hmul
    have heven : X % 2 = 0 := by rw [hx]; simp
    have hodd := hX.2
    omega

/-- Every displayed successor is prime to three. This lemma makes no
assertion about the oldest state of a finite path. -/
theorem successor_not_divisible_by_three {e Y X : ℕ}
    (hstep : 3 * Y + 1 = 2 ^ e * X) : ¬ 3 ∣ X := by
  intro hX
  have hdiv : 3 ∣ 2 ^ e * X := dvd_mul_of_dvd_right hX (2 ^ e)
  have hmod := Nat.mod_eq_zero_of_dvd hdiv
  rw [← hstep] at hmod
  simp [Nat.add_mod, Nat.mul_mod] at hmod

/-- Unit cancellation: any two satisfying endpoints share one residue class.
This theorem does not construct a residue representative or imply an
interval, injection, population, or repertoire bound. -/
theorem endpoints_modEq {w : ExponentWord} {X Y : ℕ}
    (hX : Congruent w X) (hY : Congruent w Y) :
    Nat.ModEq (3 ^ w.length) X Y := by
  unfold Congruent at hX hY
  have hunit : Nat.gcd (3 ^ w.length) (2 ^ totalExponent w) = 1 :=
    ((show Nat.Coprime 3 2 from by decide).pow_left w.length).pow_right
      (totalExponent w)
  exact Nat.ModEq.cancel_left_of_coprime hunit (hX.trans hY.symm)

end Incoming
end CollatzCandidates
