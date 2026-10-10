import Mathlib.Data.Nat.Basic

/-!
# Chronological exponent words

Candidate LEAN01 shared word algebra.

An exponent word `e = [e₀, …, eₖ₋₁]` records chronological accelerated
odd-to-odd Collatz steps

`2 ^ eⱼ * xⱼ₊₁ = 3 * xⱼ + 1`.

The shared numerator is the BF54.3 / compressed CC-R1 numerator

`ρ(e) = ∑ⱼ 3 ^ (k - 1 - j) * 2 ^ (e₀ + ⋯ + eⱼ₋₁)`.

It is defined recursively from the left so that the empty-word convention is
definitionally `ρ([]) = 0`.  The proved append law is the main reusable
composition interface for both cyclic and incoming-word consumers.

Source pins and scope are recorded in LEAN01 LWORD1/01.
-/

namespace CollatzCandidates
namespace Words

/-- A finite chronological word of accelerated odd-to-odd exponents.

No positivity hypothesis is built into the carrier.  Consumers that reconstruct
actual odd Collatz histories impose `0 < eⱼ` separately. -/
abbrev ExponentWord := List ℕ

/-- Total power of two cleared across a chronological exponent word. -/
def totalExponent : ExponentWord → ℕ
  | [] => 0
  | e :: es => e + totalExponent es

/-- Sum of the first `j` exponents.  This is the prefix exponent appearing in
the explicit numerator formula. -/
def prefixExponent (w : ExponentWord) (j : ℕ) : ℕ :=
  totalExponent (w.take j)

/-- Shared affine numerator.

For a nonempty word `e :: es`, the first additive Collatz contribution picks
up one factor of `3` for every later odd step, while every later contribution
picks up the initial factor `2 ^ e`. -/
def numerator : ExponentWord → ℕ
  | [] => 0
  | e :: es => 3 ^ es.length + 2 ^ e * numerator es


/-- Derived closed-form evaluator with an explicit accumulated prefix exponent.

`prefixWeightedSum p w` is the finite sum
`∑ⱼ 3 ^ (|w| - 1 - j) * 2 ^ (p + Eⱼ)`, written recursively to avoid
introducing a second foundational numerator.  The theorem
`prefixWeightedSum_eq` below identifies it with `2 ^ p * numerator w`. -/
def prefixWeightedSum (prefix : ℕ) : ExponentWord → ℕ
  | [] => 0
  | e :: es =>
      3 ^ es.length * 2 ^ prefix + prefixWeightedSum (prefix + e) es

/-- The numerator of the cleared affine map applied to an initial integer `x`.
For an actual Collatz exponent word this is the right-hand side of

`2 ^ totalExponent w * x_final = affineNumerator w x_initial`.
-/
def affineNumerator (w : ExponentWord) (x : ℕ) : ℕ :=
  3 ^ w.length * x + numerator w

@[simp] theorem totalExponent_nil : totalExponent [] = 0 := rfl

@[simp] theorem totalExponent_cons (e : ℕ) (es : ExponentWord) :
    totalExponent (e :: es) = e + totalExponent es := rfl

@[simp] theorem numerator_nil : numerator [] = 0 := rfl

@[simp] theorem numerator_cons (e : ℕ) (es : ExponentWord) :
    numerator (e :: es) = 3 ^ es.length + 2 ^ e * numerator es := rfl

@[simp] theorem numerator_singleton (e : ℕ) : numerator [e] = 1 := by
  simp [numerator]


/-- Closed-sum identity for the shared numerator.

The left side is the explicit BF54.3 sum with initial prefix `prefix`;
specializing `prefix = 0` gives the source numerator exactly. -/
theorem prefixWeightedSum_eq (prefix : ℕ) (w : ExponentWord) :
    prefixWeightedSum prefix w = 2 ^ prefix * numerator w := by
  induction w generalizing prefix with
  | nil =>
      simp [prefixWeightedSum, numerator]
  | cons e es ih =>
      simp only [prefixWeightedSum, numerator_cons, ih, pow_add, Nat.mul_add]
      ac_rfl

theorem numerator_eq_closed_sum (w : ExponentWord) :
    numerator w = prefixWeightedSum 0 w := by
  simpa using (prefixWeightedSum_eq 0 w).symm

theorem totalExponent_append (a b : ExponentWord) :
    totalExponent (a ++ b) = totalExponent a + totalExponent b := by
  induction a with
  | nil =>
      simp [totalExponent]
  | cons e a ih =>
      simp [totalExponent, ih, Nat.add_assoc]

@[simp] theorem prefixExponent_zero (w : ExponentWord) :
    prefixExponent w 0 = 0 := by
  simp [prefixExponent, totalExponent]

@[simp] theorem prefixExponent_length (w : ExponentWord) :
    prefixExponent w w.length = totalExponent w := by
  simp [prefixExponent]

/-- Chronological concatenation law for the shared numerator.

If `a` is traversed before `b`, then contributions from `a` acquire one
factor of `3` for each step of `b`, while contributions from `b` acquire
the cleared power `2 ^ totalExponent a`. -/
theorem numerator_append (a b : ExponentWord) :
    numerator (a ++ b) =
      3 ^ b.length * numerator a + 2 ^ totalExponent a * numerator b := by
  induction a with
  | nil =>
      simp [numerator, totalExponent]
  | cons e a ih =>
      simp only [List.cons_append, numerator_cons, List.length_append,
        totalExponent_cons, ih, pow_add, Nat.mul_add, Nat.add_mul]
      ac_rfl

/-- One-step append form used directly by the BF54 incoming-word induction:
`Cₖ₊₁ = 3 Cₖ + 2 ^ Eₖ`. -/
theorem numerator_append_singleton (w : ExponentWord) (e : ℕ) :
    numerator (w ++ [e]) = 3 * numerator w + 2 ^ totalExponent w := by
  rw [numerator_append]
  simp [numerator]

/-- Cleared affine composition for chronological concatenation. -/
theorem affineNumerator_append (a b : ExponentWord) (x : ℕ) :
    affineNumerator (a ++ b) x =
      3 ^ b.length * affineNumerator a x +
        2 ^ totalExponent a * numerator b := by
  simp only [affineNumerator, List.length_append, numerator_append, pow_add,
    Nat.mul_add]
  ac_rfl

end Words
end CollatzCandidates
