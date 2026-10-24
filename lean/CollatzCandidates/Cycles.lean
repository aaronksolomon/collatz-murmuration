import CollatzCandidates.Words
import Lean.Elab.Tactic.Omega
import Mathlib.Tactic.Ring
import Mathlib.Data.List.Rotate
import Mathlib.Algebra.Ring.Parity
import Mathlib.Algebra.Ring.Int.Parity
import Mathlib.RingTheory.Int.Basic
import Mathlib.RingTheory.Coprime.Lemmas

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


/-!
## Cyclic numerator propagation and positive-root bridge

Source-only candidate (uncompiled). These lemmas retain the existing signed
raw recurrence and the single shared Words.numerator. Divisibility is
propagated forward using only gcd(D,2)=1, not any gcd(D,3) assertion.
-/

/-- Adjacent-root relation for one positive-exponent *compressed* odd step.
This equality itself is valid even for exponent zero. -/
theorem numerator_adjacent (e : ℕ) (v : ExponentWord) :
    (2 : ℤ) ^ e * (numerator (v ++ [e]) : ℤ) =
      3 * (numerator (e :: v) : ℤ) + determinant (e :: v) := by
  simp [numerator_append_singleton, numerator_cons,
    determinant, totalExponent_cons, pow_add, pow_succ] <;> ring

/-- The signed determinant is odd as soon as the *initial* exponent is
strictly positive. In particular no gcd(D,3) claim is needed. -/
theorem determinant_odd_cons (e : ℕ) (v : ExponentWord)
    (he : 0 < e) : Odd (determinant (e :: v)) := by
  have hE : totalExponent (e :: v) ≠ 0 := by
    simp only [totalExponent_cons]
    omega
  have h2 : Even ((2 : ℤ) ^ totalExponent (e :: v)) :=
    (show Even (2 : ℤ) from even_two).pow_of_ne_zero hE
  have h3base : Odd (3 : ℤ) := ⟨1, by ring⟩
  have h3 : Odd ((3 : ℤ) ^ (e :: v).length) := h3base.pow
  simpa only [determinant] using h2.sub_odd h3

/-- CC-R5 forward integer-divisibility transfer for the next actual phase.
Unlike the old CC-R5 proof text, this uses coprimality with 2 alone. -/
theorem numerator_divisible_after_first {e : ℕ} {v : ExponentWord}
    (he : 0 < e)
    (h : determinant (e :: v) ∣ (numerator (e :: v) : ℤ)) :
    determinant (e :: v) ∣ (numerator (v ++ [e]) : ℤ) := by
  have hcop : IsCoprime (determinant (e :: v)) ((2 : ℤ) ^ e) :=
    (Int.isCoprime_two_right.mpr (determinant_odd_cons e v he)).pow_right
  have hproduct : determinant (e :: v) ∣
      (2 : ℤ) ^ e * (numerator (v ++ [e]) : ℤ) := by
    rw [numerator_adjacent]
    exact dvd_add (h.mul_left (3 : ℤ)) (dvd_refl _)
  exact hcop.dvd_of_dvd_mul_left hproduct

/-- A nonempty odd-exponent word has strictly positive numerator.
No determinant or integrality premise is used. -/
theorem numerator_cons_positive (e : ℕ) (v : ExponentWord) :
    0 < numerator (e :: v) := by
  rw [numerator_cons]
  have hp : 0 < (3 : ℕ) ^ v.length :=
    Nat.pow_pos (by decide : 0 < (3 : ℕ))
  omega

/-- A supplied raw integer cycle of positive determinant and nonempty word
has a positive *actual* root. No new root is existentially selected. -/
theorem RawCycle.root_positive {w : ExponentWord}
    (c : RawCycle w) (hw : w ≠ [])
    (hD : 0 < determinant w) : 0 < c.root := by
  cases w with
  | nil => contradiction
  | cons e v =>
      have hp : (0 : ℤ) < (numerator (e :: v) : ℤ) :=
        Int.ofNat_lt.mpr (numerator_cons_positive e v)
      by_contra hnot
      have hnonpos : c.root ≤ 0 := le_of_not_gt hnot
      have hm : determinant (e :: v) * c.root ≤ 0 :=
        mul_nonpos_of_nonneg_of_nonpos (le_of_lt hD) hnonpos
      rw [c.balance] at hm
      omega


/-- Cyclic re-rooting preserves the same signed determinant. The proof is
finite word algebra, and does not assume a positive/integer cycle. -/
theorem determinant_rotate (w : ExponentWord) (s : ℕ)
    (hs : s ≤ w.length) :
    determinant (w.rotate s) = determinant w := by
  have hrot : w.rotate s = w.drop s ++ w.take s :=
    List.rotate_eq_drop_append_take hs
  have htotal : totalExponent (w.rotate s) = totalExponent w := by
    calc
      totalExponent (w.rotate s) =
          totalExponent (w.drop s ++ w.take s) := by rw [hrot]
      _ = totalExponent (w.take s ++ w.drop s) := by
        simp only [totalExponent_append]
        omega
      _ = totalExponent w := by rw [List.take_append_drop]
  have hlen : (w.rotate s).length = w.length := List.length_rotate w s
  simp only [determinant, htotal, hlen]

/-!
## Complete one-root integer recurrence: LCYCLE1/06 source-only continuation

This section has NOT been compiled or reviewed. It proves the *proposed*
converse of the earlier RawCycle.oneRootNecessary without introducing a
separate numerator or treating physical integrality as a constructor field.
The all-positive-letter hypothesis is explicit; no least-period theorem is
claimed. The raw signed conclusion deliberately includes negative cycles.
-/

/-- Positive-letter nonempty words have odd, hence nonzero, signed
determinant. The nonemptiness assumption matters: D([]) = 0. -/
theorem determinant_ne_zero_of_positive_letters (w : ExponentWord)
    (hw : w ≠ []) (hletters : ∀ e ∈ w, 0 < e) :
    determinant w ≠ 0 := by
  cases w with
  | nil => contradiction
  | cons e v =>
      have he : 0 < e := hletters e (by simp)
      have hodd := determinant_odd_cons e v he
      intro hz
      rw [hz] at hodd
      exact Int.not_odd_zero hodd

/-- A single determinant/numerator quotient at the *starting* cut
constructs the entire genuine integer prefix path, and identifies
both endpoints with their rotated numerator quotients.

Proof invariant: if the consumed prefix is a, the remaining suffix is b.
In the induction step e::a, move e to the end of b, and use the
already proved one-letter divisibility transfer. Thus every integer
intermediate is derived from ONE initial quotient, rather than assumed. -/
theorem Path.of_divisible_split (a : ExponentWord) :
    ∀ b : ExponentWord,
      (∀ e ∈ a ++ b, 0 < e) →
      determinant (a ++ b) ∣ (numerator (a ++ b) : ℤ) →
      ∃ x y : ℤ, Path a x y ∧
        determinant (a ++ b) * x = (numerator (a ++ b) : ℤ) ∧
        determinant (a ++ b) * y = (numerator (b ++ a) : ℤ) := by
  induction a with
  | nil =>
      intro b hletters hd
      obtain ⟨x, hx⟩ := hd
      exact ⟨x, x, Path.nil x, by simpa using hx.symm,
        by simpa using hx.symm⟩
  | cons e a ih =>
      intro b hletters hd
      have he : 0 < e := hletters e (by simp)
      have hdFirst : determinant (e :: (a ++ b)) ∣
          (numerator (e :: (a ++ b)) : ℤ) := by
        simpa only [List.cons_append] using hd
      have hdRotate : determinant (e :: (a ++ b)) ∣
          (numerator ((a ++ b) ++ [e]) : ℤ) :=
        numerator_divisible_after_first he hdFirst
      have hdet : determinant (a ++ (b ++ [e])) =
          determinant ((e :: a) ++ b) := by
        simp [determinant, totalExponent_append, totalExponent_cons,
          List.length_append, Nat.add_assoc, Nat.add_comm,
          Nat.add_left_comm]
      have hlettersRot : ∀ f ∈ a ++ (b ++ [e]), 0 < f := by
        intro f hf
        apply hletters f
        simpa [List.mem_append, List.mem_cons, or_assoc, or_comm,
          or_left_comm] using hf
      have hdTail : determinant (a ++ (b ++ [e])) ∣
          (numerator (a ++ (b ++ [e])) : ℤ) := by
        rw [hdet]
        simpa only [List.append_assoc, List.cons_append] using hdRotate
      obtain ⟨y, z, hrest, hy, hz⟩ :=
        ih (b ++ [e]) hlettersRot hdTail
      obtain ⟨x, hx⟩ := hd
      have hD : determinant ((e :: a) ++ b) ≠ 0 := by
        have hodd : Odd (determinant ((e :: a) ++ b)) := by
          simpa only [List.cons_append] using
            (determinant_odd_cons e (a ++ b) he)
        intro hzero
        rw [hzero] at hodd
        exact Int.not_odd_zero hodd
      have hy' : determinant ((e :: a) ++ b) * y =
          (numerator ((a ++ b) ++ [e]) : ℤ) := by
        calc
          determinant ((e :: a) ++ b) * y =
              determinant (a ++ (b ++ [e])) * y := by rw [hdet]
          _ = (numerator (a ++ (b ++ [e])) : ℤ) := hy
          _ = (numerator ((a ++ b) ++ [e]) : ℤ) := by
            simp only [List.append_assoc]
      have hstep : (2 : ℤ) ^ e * y = 3 * x + 1 := by
        apply mul_left_cancel₀ hD
        calc
          determinant ((e :: a) ++ b) * ((2 : ℤ) ^ e * y) =
              (2 : ℤ) ^ e *
                (determinant ((e :: a) ++ b) * y) := by ring
          _ = (2 : ℤ) ^ e *
                (numerator ((a ++ b) ++ [e]) : ℤ) := by rw [hy']
          _ = 3 * (numerator (e :: (a ++ b)) : ℤ) +
                determinant (e :: (a ++ b)) :=
            numerator_adjacent e (a ++ b)
          _ = determinant ((e :: a) ++ b) * (3 * x + 1) := by
            change 3 * (numerator ((e :: a) ++ b) : ℤ) +
                determinant ((e :: a) ++ b) =
                  determinant ((e :: a) ++ b) * (3 * x + 1)
            rw [hx]
            ring
      have hz' : determinant ((e :: a) ++ b) * z =
          (numerator (b ++ (e :: a)) : ℤ) := by
        calc
          determinant ((e :: a) ++ b) * z =
              determinant (a ++ (b ++ [e])) * z := by rw [hdet]
          _ = (numerator ((b ++ [e]) ++ a) : ℤ) := hz
          _ = (numerator (b ++ (e :: a)) : ℤ) := by
            simp only [List.append_assoc, List.singleton_append]
      exact ⟨x, z, Path.cons hstep hrest, hx.symm, hz'⟩

/-- CC-R5 signed integer sufficiency for a nonempty positive-letter word:
one determinant divisibility constructs an ACTUAL closed chronological
integer path, not merely all integer numerical quotients. The root equation
is a proved consequence, and may have negative root when D < 0. -/
theorem RawCycle.exists_of_one_root (w : ExponentWord)
    (hw : w ≠ []) (hletters : ∀ e ∈ w, 0 < e)
    (hd : determinant w ∣ (numerator w : ℤ)) :
    ∃ c : RawCycle w, determinant w * c.root = (numerator w : ℤ) := by
  have hD : determinant w ≠ 0 :=
    determinant_ne_zero_of_positive_letters w hw hletters
  have hletters' : ∀ e ∈ w ++ [], 0 < e := by
    simpa using hletters
  have hd' : determinant (w ++ []) ∣
      (numerator (w ++ []) : ℤ) := by simpa using hd
  obtain ⟨x, y, hpath, hx, hy⟩ :=
    Path.of_divisible_split w [] hletters' hd'
  have hxy : x = y := by
    apply mul_left_cancel₀ hD
    calc
      determinant w * x = (numerator w : ℤ) := by simpa using hx
      _ = determinant w * y := by simpa using hy.symm
  have hclosed : Path w x x := by simpa only [← hxy] using hpath
  exact ⟨⟨x, hclosed⟩, by simpa using hx⟩

/-- A nonempty genuine word has no freedom to pick a second integer root,
even if its printed word repeats a smaller period. This does not assert
that the listed word length is least period. -/
theorem RawCycle.root_unique {w : ExponentWord} (c d : RawCycle w)
    (hw : w ≠ []) (hletters : ∀ e ∈ w, 0 < e) :
    c.root = d.root := by
  have hD := determinant_ne_zero_of_positive_letters w hw hletters
  apply mul_left_cancel₀ hD
  exact c.balance.trans d.balance.symm

/-- A genuine positive-exponent signed recurrence forces its source odd.
The destination's oddness needs the next edge or cyclic closure. -/
theorem odd_source_of_positive_exponent {e : ℕ} {x y : ℤ}
    (he : 0 < e) (hstep : (2 : ℤ) ^ e * y = 3 * x + 1) :
    Odd x := by
  have hevenpow : Even ((2 : ℤ) ^ e) :=
    (show Even (2 : ℤ) from even_two).pow_of_ne_zero (by omega)
  have heven : Even (3 * x + 1) := by
    rw [← hstep]
    exact hevenpow.mul_right y
  have hoddproduct : Odd (3 * x) := even_add_one.mp heven
  exact (Int.odd_mul.mp hoddproduct).2

/-- The supplied literal closed path is rooted at an odd signed integer.
No separate parity or rational-root premise is inserted into RawCycle. -/
theorem RawCycle.root_odd_of_positive_letters {w : ExponentWord}
    (c : RawCycle w) (hw : w ≠ [])
    (hletters : ∀ e ∈ w, 0 < e) : Odd c.root := by
  cases w with
  | nil => contradiction
  | cons e v =>
      have he : 0 < e := hletters e (by simp)
      cases c.path with
      | cons first rest =>
          exact odd_source_of_positive_exponent he first

/-- Odd successor means the displayed power of two is exact: the extra
factor 2 would force that actual successor to be even. -/
theorem exact_power_of_odd_successor {e : ℕ} {x y : ℤ}
    (hodd : Odd y) (hstep : (2 : ℤ) ^ e * y = 3 * x + 1) :
    (2 : ℤ) ^ e ∣ 3 * x + 1 ∧
      ¬ (2 : ℤ) ^ (e + 1) ∣ 3 * x + 1 := by
  constructor
  · exact ⟨y, hstep.symm⟩
  · rintro ⟨q, hq⟩
    have hmul : (2 : ℤ) ^ e * y = (2 : ℤ) ^ e * (2 * q) := by
      calc
        (2 : ℤ) ^ e * y = 3 * x + 1 := hstep
        _ = (2 : ℤ) ^ (e + 1) * q := hq
        _ = (2 : ℤ) ^ e * (2 * q) := by rw [pow_succ]; ring
    have hy : y = 2 * q :=
      mul_left_cancel₀ (pow_ne_zero e (by decide : (2 : ℤ) ≠ 0)) hmul
    obtain ⟨k, hk⟩ := hodd
    rw [hy] at hk
    omega

/-- Positive determinant for a real nonempty raw cycle follows from its
positive physical root and the positive shared numerator; it is not
postulated in the raw carrier. -/
theorem RawCycle.det_positive_of_positive_root {w : ExponentWord}
    (c : RawCycle w) (hw : w ≠ []) (hroot : 0 < c.root) :
    0 < determinant w := by
  cases w with
  | nil => contradiction
  | cons e v =>
      have hn : (0 : ℤ) < (numerator (e :: v) : ℤ) :=
        Int.ofNat_lt.mpr (numerator_cons_positive e v)
      have hprod : (0 : ℤ) < determinant (e :: v) * c.root := by
        rw [c.balance]
        exact hn
      exact pos_of_mul_pos_left hprod hroot.le


/-- The first source of any genuine positive-exponent signed path is odd.
The path's terminal may be even unless it participates in a following
positive-exponent edge or is the closed cyclic source again. -/
theorem Path.first_source_odd {e : ℕ} {v : ExponentWord} {x z : ℤ}
    (h : Path (e :: v) x z) (he : 0 < e) : Odd x := by
  cases h with
  | cons first rest =>
      exact odd_source_of_positive_exponent he first

/-- The actual FIRST edge of a closed positive-letter path has an odd
successor and hence exactly the prescribed two-adic exponent. No path
witness is replaced by an unrelated arithmetic quotient. For v = [],
the successor is the original root; for v = f::fs, the next genuine edge
forces that same successor odd. -/
theorem RawCycle.first_edge_exact {e : ℕ} {v : ExponentWord}
    (c : RawCycle (e :: v))
    (hletters : ∀ f ∈ e :: v, 0 < f) :
    ∃ y : ℤ, (2 : ℤ) ^ e * y = 3 * c.root + 1 ∧
      Odd y ∧
      (2 : ℤ) ^ e ∣ 3 * c.root + 1 ∧
      ¬ (2 : ℤ) ^ (e + 1) ∣ 3 * c.root + 1 := by
  rcases c with ⟨x, hpath⟩
  cases hpath with
  | @cons v e x y z first rest =>
      have he : 0 < e := hletters e (by simp)
      have hyodd : Odd y := by
        cases v with
        | nil =>
            cases rest with
            | nil _ =>
                exact odd_source_of_positive_exponent he first
        | cons f fs =>
            have hf : 0 < f := hletters f (by simp)
            exact Path.first_source_odd rest hf
      obtain ⟨hdiv, hnotdiv⟩ :=
        exact_power_of_odd_successor hyodd first
      exact ⟨y, first, hyodd, hdiv, hnotdiv⟩


/-- Sign equivalence at the supplied actual physical root of any
nonempty raw integer cycle. A negative signed root is not a
positive accelerated Collatz orbit. -/
theorem RawCycle.root_positive_iff_det_positive {w : ExponentWord}
    (c : RawCycle w) (hw : w ≠ []) :
    0 < c.root ↔ 0 < determinant w :=
  ⟨c.det_positive_of_positive_root hw, c.root_positive hw⟩

/-- The positive branch of one-root sufficiency: a positive signed
determinant and the one-root divisor condition construct an ACTUAL
positive-root closed integer path with exactly the supplied word.
Oddness of all physical phases and exact exponent semantics are
separate derived results, not fields of RawCycle. -/
theorem RawCycle.exists_positive_of_one_root (w : ExponentWord)
    (hw : w ≠ []) (hletters : ∀ e ∈ w, 0 < e)
    (hD : 0 < determinant w)
    (hd : determinant w ∣ (numerator w : ℤ)) :
    ∃ c : RawCycle w,
      0 < c.root ∧
      determinant w * c.root = (numerator w : ℤ) := by
  obtain ⟨c, hc⟩ := RawCycle.exists_of_one_root w hw hletters hd
  exact ⟨c, c.root_positive hw hD, hc⟩


/-!
## All actual positive odd exact edges and the nontrivial strict strip

LCYCLE1/08 source-only draft. This uses the checked RawCycle/Path and the single
Words numerator. It is NOT checked by Lean or independently reviewed.
-/

/-- Literal raw paths transmit positive physical states without casting them
to Nat or selecting replacement witnesses. -/
theorem Path.end_positive {w : ExponentWord} {x y : ℤ}
    (h : Path w x y) : 0 < x → 0 < y := by
  induction h with
  | nil _ => exact id
  | @cons w e x m y hstep htail ih =>
      intro hx
      have hp2 : (0 : ℤ) < (2 : ℤ) ^ e := pow_pos (by decide) _
      have hp : (0 : ℤ) < (2 : ℤ) ^ e * m := by
        rw [hstep]
        omega
      exact ih (pos_of_mul_pos_right hp hp2.le)

/-- For each specific occurrence e in the literal word w=a++(e::b),
split the SAME actual Path, obtaining its physical source u and successor v.
The odd terminal together with positive letters forces both vertices odd and
e to be the exact two-adic exponent. -/
theorem Path.edge_at_split_odd_exact {w : ExponentWord} {x z : ℤ}
    (h : Path w x z) (hletters : ∀ f ∈ w, 0 < f)
    (hzOdd : Odd z)
    (a b : ExponentWord) (e : ℕ) (hsplit : w = a ++ (e :: b)) :
    ∃ u v : ℤ,
      Path a x u ∧ Path (e :: b) u z ∧
      (2 : ℤ) ^ e * v = 3 * u + 1 ∧
      Odd u ∧ Odd v ∧
      (2 : ℤ) ^ e ∣ 3 * u + 1 ∧
      ¬ (2 : ℤ) ^ (e + 1) ∣ 3 * u + 1 := by
  have hfull : Path (a ++ (e :: b)) x z := by
    rw [← hsplit]
    exact h
  obtain ⟨u, hbefore, hafter⟩ := Path.split hfull
  cases hafter with
  | @cons b e u v z first tail =>
      have he : 0 < e := hletters e (by rw [hsplit]; simp)
      have huOdd : Odd u := odd_source_of_positive_exponent he first
      have hvOdd : Odd v := by
        cases b with
        | nil =>
            cases tail with
            | nil _ => exact hzOdd
        | cons f fs =>
            have hf : 0 < f := hletters f (by rw [hsplit]; simp)
            exact Path.first_source_odd tail hf
      obtain ⟨hdiv, hnot⟩ := exact_power_of_odd_successor hvOdd first
      exact ⟨u, v, hbefore, Path.cons first tail, first,
        huOdd, hvOdd, hdiv, hnot⟩

/-- Positivity of BOTH physical vertices at every listed edge, based on the
same literal prefix path. No extra path carrier is constructed. -/
theorem Path.edge_at_split_positive_odd_exact
    {w : ExponentWord} {x z : ℤ}
    (h : Path w x z) (hletters : ∀ f ∈ w, 0 < f)
    (hx : 0 < x) (hzOdd : Odd z)
    (a b : ExponentWord) (e : ℕ) (hsplit : w = a ++ (e :: b)) :
    ∃ u v : ℤ,
      0 < u ∧ 0 < v ∧
      Path a x u ∧ Path (e :: b) u z ∧
      (2 : ℤ) ^ e * v = 3 * u + 1 ∧
      Odd u ∧ Odd v ∧
      (2 : ℤ) ^ e ∣ 3 * u + 1 ∧
      ¬ (2 : ℤ) ^ (e + 1) ∣ 3 * u + 1 := by
  obtain ⟨u, v, hp, hs, hstep, hOddU, hOddV, hdiv, hnot⟩ :=
    h.edge_at_split_odd_exact hletters hzOdd a b e hsplit
  have hu : 0 < u := hp.end_positive hx
  have hv : 0 < v := by
    have hp2 : (0 : ℤ) < (2 : ℤ) ^ e := pow_pos (by decide) _
    have hprod : (0 : ℤ) < (2 : ℤ) ^ e * v := by
      rw [hstep]
      omega
    exact pos_of_mul_pos_right hprod hp2.le
  exact ⟨u, v, hu, hv, hp, hs, hstep,
    hOddU, hOddV, hdiv, hnot⟩

/-- Every chronological letter, including repeated occurrences, has its
correct physical positive odd endpoints and EXACT exponent in a closed cycle.
The unchanged RawCycle.path is split once at the specified letter. -/
theorem RawCycle.all_edges_positive_odd_exact {w : ExponentWord}
    (c : RawCycle w) (hw : w ≠ [])
    (hletters : ∀ e ∈ w, 0 < e) (hD : 0 < determinant w)
    (a b : ExponentWord) (e : ℕ) (hsplit : w = a ++ (e :: b)) :
    ∃ u v : ℤ,
      0 < u ∧ 0 < v ∧
      Path a c.root u ∧ Path (e :: b) u c.root ∧
      (2 : ℤ) ^ e * v = 3 * u + 1 ∧
      Odd u ∧ Odd v ∧
      (2 : ℤ) ^ e ∣ 3 * u + 1 ∧
      ¬ (2 : ℤ) ^ (e + 1) ∣ 3 * u + 1 := by
  exact c.path.edge_at_split_positive_odd_exact hletters
    (c.root_positive hw hD)
    (c.root_odd_of_positive_letters hw hletters)
    a b e hsplit

/-- Every edge from a positive integer state satisfies 3*x+1 ≤ 4*x.
Induct on the literal Path; the intermediate state used by the next edge
comes from this exact path, not a separately constructed quotient. -/
theorem Path.upper_power_le {w : ExponentWord} {x y : ℤ}
    (h : Path w x y) : 0 < x →
    (2 : ℤ) ^ totalExponent w * y ≤ (4 : ℤ) ^ w.length * x := by
  induction h with
  | nil _ =>
      intro hx
      simp [totalExponent]
  | @cons w e x m y hstep htail ih =>
      intro hx
      have hp2 : (0 : ℤ) < (2 : ℤ) ^ e := pow_pos (by decide) _
      have hm : 0 < m := by
        have hp : (0 : ℤ) < (2 : ℤ) ^ e * m := by
          rw [hstep]
          omega
        exact pos_of_mul_pos_right hp hp2.le
      have htailBound := ih hm
      have hp4 : (0 : ℤ) < (4 : ℤ) ^ w.length :=
        pow_pos (by decide) _
      have hlocal : 3 * x + 1 ≤ 4 * x := by omega
      calc
        (2 : ℤ) ^ totalExponent (e :: w) * y =
            (2 : ℤ) ^ e * ((2 : ℤ) ^ totalExponent w * y) := by
          simp only [totalExponent_cons, pow_add]
          ring
        _ ≤ (2 : ℤ) ^ e * ((4 : ℤ) ^ w.length * m) :=
          mul_le_mul_of_nonneg_left htailBound hp2.le
        _ = (4 : ℤ) ^ w.length * ((2 : ℤ) ^ e * m) := by ring
        _ = (4 : ℤ) ^ w.length * (3 * x + 1) := by rw [hstep]
        _ ≤ (4 : ℤ) ^ w.length * (4 * x) :=
          mul_le_mul_of_nonneg_left hlocal hp4.le
        _ = (4 : ℤ) ^ (e :: w).length * x := by
          simp only [List.length_cons, pow_succ]
          ring

/-- The FIRST state x>1 gives a strict local bound. All later states
require only positivity, so no 'all states >1' lemma is needed. -/
theorem Path.upper_power_lt_of_start_gt_one
    {e : ℕ} {w : ExponentWord} {x y : ℤ}
    (h : Path (e :: w) x y) (hx : 1 < x) :
    (2 : ℤ) ^ totalExponent (e :: w) * y <
      (4 : ℤ) ^ (e :: w).length * x := by
  cases h with
  | @cons w e x m y hstep htail =>
      have hp2 : (0 : ℤ) < (2 : ℤ) ^ e := pow_pos (by decide) _
      have hm : 0 < m := by
        have hp : (0 : ℤ) < (2 : ℤ) ^ e * m := by
          rw [hstep]
          omega
        exact pos_of_mul_pos_right hp hp2.le
      have htailBound := htail.upper_power_le hm
      have hp4 : (0 : ℤ) < (4 : ℤ) ^ w.length :=
        pow_pos (by decide) _
      have hlocal : 3 * x + 1 < 4 * x := by omega
      calc
        (2 : ℤ) ^ totalExponent (e :: w) * y =
            (2 : ℤ) ^ e * ((2 : ℤ) ^ totalExponent w * y) := by
          simp only [totalExponent_cons, pow_add]
          ring
        _ ≤ (2 : ℤ) ^ e * ((4 : ℤ) ^ w.length * m) :=
          mul_le_mul_of_nonneg_left htailBound hp2.le
        _ = (4 : ℤ) ^ w.length * ((2 : ℤ) ^ e * m) := by ring
        _ = (4 : ℤ) ^ w.length * (3 * x + 1) := by rw [hstep]
        _ < (4 : ℤ) ^ w.length * (4 * x) :=
          mul_lt_mul_of_pos_left hlocal hp4
        _ = (4 : ℤ) ^ (e :: w).length * x := by
          simp only [List.length_cons, pow_succ]
          ring

/-- The nontrivial (>1) PHYSICAL root makes the closed path's upper power
bound strict; a repeated trivial word [2,2] correctly fails this premise. -/
theorem RawCycle.two_pow_lt_four_pow {w : ExponentWord}
    (c : RawCycle w) (hw : w ≠ []) (hroot : 1 < c.root) :
    (2 : ℤ) ^ totalExponent w < (4 : ℤ) ^ w.length := by
  cases w with
  | nil => exact (hw rfl).elim
  | cons e v =>
      have hpath := c.path.upper_power_lt_of_start_gt_one hroot
      have hp : 0 < c.root := by omega
      exact lt_of_mul_lt_mul_right hpath hp.le

/-- For a genuine nontrivial positive integer cycle, the original strict
strip follows from the actual signed RawCycle and root>1, NOT from a
positive rational word or printed word length>1. -/
theorem RawCycle.strict_strip_of_root_gt_one {w : ExponentWord}
    (c : RawCycle w) (hw : w ≠ []) (hroot : 1 < c.root) :
    w.length < totalExponent w ∧ totalExponent w < 2 * w.length := by
  have hD : 0 < determinant w :=
    c.det_positive_of_positive_root hw (by omega)
  have hlowInt :
      (3 : ℤ) ^ w.length < (2 : ℤ) ^ totalExponent w := by
    dsimp [determinant] at hD
    omega
  have hlowNat :
      (3 : ℕ) ^ w.length < (2 : ℕ) ^ totalExponent w := by
    apply Int.ofNat_lt.mp
    simpa using hlowInt
  have hhighInt :
      (2 : ℤ) ^ totalExponent w < (4 : ℤ) ^ w.length :=
    c.two_pow_lt_four_pow hw hroot
  have hhighNat :
      (2 : ℕ) ^ totalExponent w < (4 : ℕ) ^ w.length := by
    apply Int.ofNat_lt.mp
    simpa using hhighInt
  constructor
  · by_contra hn
    have hnu : totalExponent w ≤ w.length := Nat.le_of_not_gt hn
    have hp2 :
        (2 : ℕ) ^ totalExponent w ≤ (2 : ℕ) ^ w.length :=
      Nat.pow_le_pow_right (by decide) hnu
    have hp3 :
        (2 : ℕ) ^ w.length ≤ (3 : ℕ) ^ w.length :=
      Nat.pow_le_pow_left (by decide) w.length
    exact (not_lt_of_ge (hp2.trans hp3)) hlowNat
  · have hfour :
        (4 : ℕ) ^ w.length = (2 : ℕ) ^ (2 * w.length) := by
      rw [show (4 : ℕ) = (2 : ℕ) ^ 2 by decide, pow_mul]
    have hpowers :
        (2 : ℕ) ^ totalExponent w < (2 : ℕ) ^ (2 * w.length) := by
      simpa only [hfour] using hhighNat
    exact (Nat.pow_lt_pow_iff_right (by decide : (1 : ℕ) < 2)).mp hpowers

/-- A single positive signed D-divisor and the exact nontriviality test
rho(w) != D(w) construct one ACTUAL positive nontrivial integer cycle
with the strict strip; least period remains separate. -/
theorem RawCycle.exists_nontrivial_strip_of_one_root
    (w : ExponentWord) (hw : w ≠ [])
    (hletters : ∀ e ∈ w, 0 < e)
    (hD : 0 < determinant w)
    (hdiv : determinant w ∣ (numerator w : ℤ))
    (hnontrivial : (numerator w : ℤ) ≠ determinant w) :
    ∃ c : RawCycle w,
      1 < c.root ∧
      w.length < totalExponent w ∧
      totalExponent w < 2 * w.length ∧
      determinant w * c.root = (numerator w : ℤ) := by
  obtain ⟨c, hpositive, hbalance⟩ :=
    RawCycle.exists_positive_of_one_root w hw hletters hD hdiv
  have hnotOne : c.root ≠ 1 := by
    intro hOne
    apply hnontrivial
    calc
      (numerator w : ℤ) = determinant w * c.root := hbalance.symm
      _ = determinant w := by rw [hOne]; ring
  have hgt : 1 < c.root := by omega
  obtain ⟨hlo, hhi⟩ := c.strict_strip_of_root_gt_one hw hgt
  exact ⟨c, hgt, hlo, hhi, hbalance⟩



/-!
## CC binary parity paths to chronological positive odd-step words

A binary source path uses the actual accelerated CC branches
  T₀(x)=x/2, T₁(x)=(3*x+1)/2.
There are no pre-assumed parity fields: the integer branch equations force
the indicated parity. All states and both endpoints belong to the SAME path.
A selected odd cut is explicitly required; no least-period assertion is hidden
in the carrier or claimed by the conversion.
-/

/-- Actual chronological binary CC branch itinerary with signed integer
vertices, using false for the even branch and true for the odd branch. -/
inductive BinaryPath : List Bool → ℤ → ℤ → Prop
  | nil (x : ℤ) : BinaryPath [] x x
  | even {bits : List Bool} {x y z : ℤ}
      (step : (2 : ℤ) * y = x) (rest : BinaryPath bits y z) :
      BinaryPath (false :: bits) x z
  | odd {bits : List Bool} {x y z : ℤ}
      (step : (2 : ℤ) * y = 3 * x + 1) (rest : BinaryPath bits y z) :
      BinaryPath (true :: bits) x z

/-- Literal splitting preserves the physical state at the binary cut. -/
theorem BinaryPath.split {a b : List Bool} {x z : ℤ}
    (h : BinaryPath (a ++ b) x z) :
    ∃ y : ℤ, BinaryPath a x y ∧ BinaryPath b y z := by
  induction a generalizing x with
  | nil =>
      exact ⟨x, BinaryPath.nil x, by simpa using h⟩
  | cons bit a ih =>
      cases bit with
      | false =>
          cases h with
          | @even _ _ y _ first rest =>
              obtain ⟨m, hp, hq⟩ := ih rest
              exact ⟨m, BinaryPath.even first hp, hq⟩
      | true =>
          cases h with
          | @odd _ _ y _ first rest =>
              obtain ⟨m, hp, hq⟩ := ih rest
              exact ⟨m, BinaryPath.odd first hp, hq⟩


/-- Concatenate ACTUAL binary subpaths at their shared physical state. -/
theorem BinaryPath.append {a b : List Bool} {x y z : ℤ}
    (h : BinaryPath a x y) (k : BinaryPath b y z) :
    BinaryPath (a ++ b) x z := by
  induction h generalizing b z with
  | nil x => simpa using k
  | @even bits x m y first rest ih =>
      exact BinaryPath.even first (ih k)
  | @odd bits x m y first rest ih =>
      exact BinaryPath.odd first (ih k)

/-- Positivity is propagated along the actual binary integer itinerary.
No rational replacement states or positivity fields are postulated. -/
theorem BinaryPath.end_positive {bits : List Bool} {x z : ℤ}
    (h : BinaryPath bits x z) : 0 < x → 0 < z := by
  induction h with
  | nil _ => exact id
  | @even bits x m z step rest ih =>
      intro hx
      have hm : 0 < m := by omega
      exact ih hm
  | @odd bits x m z step rest ih =>
      intro hx
      have hm : 0 < m := by omega
      exact ih hm

/-- Every declared occurrence of an odd bit yields a literal chronological
source-word decomposition; it does not select a fresh numerical root. -/
theorem binary_word_true_split {bits : List Bool} (h : true ∈ bits) :
    ∃ a b : List Bool, bits = a ++ (true :: b) := by
  induction bits with
  | nil => cases h
  | cons bit bits ih =>
      cases bit with
      | false =>
          have ht : true ∈ bits := by simpa using h
          obtain ⟨a, b, hab⟩ := ih ht
          exact ⟨false :: a, b, by simp [hab]⟩
      | true =>
          exact ⟨[], bits, rfl⟩

/-- The binary word of one odd-to-odd jump: one accelerated odd branch,
followed by e-1 accelerated even branches. Only e>0 has the stated length. -/
def binaryBlock (e : ℕ) : List Bool :=
  true :: List.replicate (e - 1) false

/-- One binary parity itinerary for an entire chronological exponent word. -/
def expandBinary : ExponentWord → List Bool
  | [] => []
  | e :: es => binaryBlock e ++ expandBinary es

/-- After a chosen odd bit, accumulate zeros in the current exponent and
start a new positive exponent whenever the next odd bit is encountered. -/
def decodeAfterOdd : List Bool → ℕ → ExponentWord
  | [], e => [e]
  | false :: bs, e => decodeAfterOdd bs (e + 1)
  | true :: bs, e => e :: decodeAfterOdd bs 1

theorem binaryBlock_succ (e : ℕ) (he : 0 < e) :
    binaryBlock (e + 1) = binaryBlock e ++ [false] := by
  cases e with
  | zero => omega
  | succ k =>
      change true :: List.replicate (k + 1) false =
        (true :: List.replicate k false) ++ [false]
      simp [List.replicate_add]

theorem decodeAfterOdd_nonempty (bs : List Bool) :
    ∀ e : ℕ, decodeAfterOdd bs e ≠ [] := by
  induction bs with
  | nil =>
      intro e
      simp [decodeAfterOdd]
  | cons bit bs ih =>
      intro e
      cases bit with
      | false => exact ih (e + 1)
      | true => simp [decodeAfterOdd]

theorem decodeAfterOdd_positive (bs : List Bool) :
    ∀ e : ℕ, 0 < e → ∀ a ∈ decodeAfterOdd bs e, 0 < a := by
  induction bs with
  | nil =>
      intro e he a ha
      simp only [decodeAfterOdd, List.mem_singleton] at ha
      subst a
      exact he
  | cons bit bs ih =>
      intro e he a ha
      cases bit with
      | false =>
          exact ih (e + 1) (by omega) a (by simpa [decodeAfterOdd] using ha)
      | true =>
          simp only [decodeAfterOdd, List.mem_cons] at ha
          rcases ha with ha | ha
          · simpa [ha] using he
          · exact ih 1 (by decide) a ha

/-- Every arbitrary binary suffix after a selected odd first bit has an
EXACT positive-letter encoding, without a pre-imposed block-shape guard. -/
theorem decodeAfterOdd_expand (bs : List Bool) :
    ∀ e : ℕ, 0 < e →
      expandBinary (decodeAfterOdd bs e) = binaryBlock e ++ bs := by
  induction bs with
  | nil =>
      intro e he
      simp [decodeAfterOdd, expandBinary]
  | cons bit bs ih =>
      intro e he
      cases bit with
      | false =>
          change expandBinary (decodeAfterOdd bs (e + 1)) =
            binaryBlock e ++ (false :: bs)
          rw [ih (e + 1) (by omega), binaryBlock_succ e he]
          simp [List.append_assoc]
      | true =>
          change binaryBlock e ++ expandBinary (decodeAfterOdd bs 1) =
            binaryBlock e ++ (true :: bs)
          rw [ih 1 (by decide)]
          simp [binaryBlock]

theorem binaryBlock_length (e : ℕ) (he : 0 < e) :
    (binaryBlock e).length = e := by
  simp only [binaryBlock, List.length_cons, List.length_replicate]
  omega

/-- Original binary length n equals sum of compressed exponents E(w). -/
theorem expandBinary_length (w : ExponentWord) :
    (∀ e ∈ w, 0 < e) →
      (expandBinary w).length = totalExponent w := by
  induction w with
  | nil =>
      intro _
      rfl
  | cons e es ih =>
      intro hp
      have he : 0 < e := hp e (by simp)
      have ht : ∀ a ∈ es, 0 < a := by
        intro a ha
        exact hp a (by simp [ha])
      change (binaryBlock e ++ expandBinary es).length =
        e + totalExponent es
      rw [List.length_append, binaryBlock_length e he, ih ht]

theorem binaryBlock_count_ones (e : ℕ) :
    (binaryBlock e).count true = 1 := by
  have hnone : ∀ k : ℕ, (List.replicate k false).count true = 0 := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih =>
        change List.count true (false :: List.replicate k false) = 0
        simpa using ih
  simp [binaryBlock, hnone]

/-- Original binary one-count equals number of chronological odd steps. -/
theorem expandBinary_count_ones (w : ExponentWord) :
    (expandBinary w).count true = w.length := by
  induction w with
  | nil => rfl
  | cons e es ih =>
      simp [expandBinary, List.count_append, binaryBlock_count_ones, ih,
        Nat.add_comm]

/-- A string of k accelerated even branches is EXACTLY multiplication
by 2^k between its actual endpoints, with no rational re-selection. -/
theorem BinaryPath.zeros_power (k : ℕ) :
    ∀ {x z : ℤ}, BinaryPath (List.replicate k false) x z →
      (2 : ℤ) ^ k * z = x := by
  induction k with
  | zero =>
      intro x z h
      cases h with
      | nil _ => simp
  | succ k ih =>
      intro x z h
      change BinaryPath (false :: List.replicate k false) x z at h
      cases h with
      | @even _ _ m _ first rest =>
          have hp := ih rest
          calc
            (2 : ℤ) ^ (k + 1) * z =
                2 * ((2 : ℤ) ^ k * z) := by rw [pow_succ]; ring
            _ = 2 * m := by rw [hp]
            _ = x := first

/-- The physical binary block from a chosen odd phase gives precisely
the corresponding raw recurrence, with the SAME start and end vertices. -/
theorem BinaryPath.one_block {e : ℕ} {x z : ℤ}
    (he : 0 < e)
    (h : BinaryPath (binaryBlock e) x z) :
    (2 : ℤ) ^ e * z = 3 * x + 1 := by
  have h' : BinaryPath (true :: List.replicate (e - 1) false) x z := h
  cases h' with
  | @odd _ _ m _ first rest =>
      have hz := BinaryPath.zeros_power (e - 1) rest
      have hpow : e = (e - 1) + 1 := by omega
      calc
        (2 : ℤ) ^ e * z =
            (2 : ℤ) ^ ((e - 1) + 1) * z :=
          congrArg (fun n : ℕ => (2 : ℤ) ^ n * z) hpow
        _ = 2 * ((2 : ℤ) ^ (e - 1) * z) := by
          rw [pow_succ]
          ring
        _ = 2 * m := by rw [hz]
        _ = 3 * x + 1 := first

/-- Compression of an ACTUAL binary path into odd-to-odd recurrence preserves
both physical endpoints, every intervening vertex at the source splitting,
the literal chronological order and each prescribed positive exponent.
No integrality is obtained by choosing a different quotient root. -/
theorem BinaryPath.toRaw {w : ExponentWord} {x z : ℤ}
    (hpositive : ∀ e ∈ w, 0 < e)
    (h : BinaryPath (expandBinary w) x z) :
    Path w x z := by
  induction w generalizing x with
  | nil =>
      cases h with
      | nil _ => exact Path.nil _
  | cons e es ih =>
      have hsplit :
          BinaryPath (binaryBlock e ++ expandBinary es) x z := h
      obtain ⟨m, hfirst, hrest⟩ := BinaryPath.split hsplit
      have he : 0 < e := hpositive e (by simp)
      have htail : ∀ a ∈ es, 0 < a := by
        intro a ha
        exact hpositive a (by simp [ha])
      exact Path.cons (BinaryPath.one_block he hfirst)
        (ih htail hrest)

/-- The original CC binary carrier: genuine integer branch itinerary.
Neither positivity nor least-period is silently inserted as a field. -/
structure BinaryCycle (bits : List Bool) where
  root : ℤ
  path : BinaryPath bits root root

/-- Starting at any chosen ODD bit of an original binary cycle, compress
ALL of its bits (not a subset) and obtain an actual RawCycle with precisely
the original root and the original closed physical path. The output certifies
n=sum exponents and u=one-count. Printed length need not be least period. -/
theorem BinaryCycle.toRaw_of_odd_start {bs : List Bool}
    (c : BinaryCycle (true :: bs)) :
    ∃ (w : ExponentWord) (d : RawCycle w),
      w ≠ [] ∧
      (∀ e ∈ w, 0 < e) ∧
      expandBinary w = true :: bs ∧
      totalExponent w = (true :: bs).length ∧
      w.length = (true :: bs).count true ∧
      d.root = c.root := by
  let w : ExponentWord := decodeAfterOdd bs 1
  have hw : w ≠ [] := decodeAfterOdd_nonempty bs 1
  have hpos : ∀ e ∈ w, 0 < e :=
    decodeAfterOdd_positive bs 1 (by decide)
  have hex : expandBinary w = true :: bs := by
    simpa [binaryBlock] using
      (decodeAfterOdd_expand bs 1 (by decide))
  have hb : BinaryPath (expandBinary w) c.root c.root := by
    rw [hex]
    exact c.path
  let d : RawCycle w := ⟨c.root, BinaryPath.toRaw hpos hb⟩
  refine ⟨w, d, hw, hpos, hex, ?_, ?_, rfl⟩
  · rw [← hex]
    exact (expandBinary_length w hpos).symm
  · rw [← hex]
    exact (expandBinary_count_ones w).symm

/-- A nontrivial positive source odd root (root>1) is sufficient for the
EXISTING physical strict strip. Neither a mere long printed word nor a
repeated trivial orbit counts as a nontrivial positive cycle. -/
theorem BinaryCycle.toNontrivialRaw_of_odd_start {bs : List Bool}
    (c : BinaryCycle (true :: bs)) (hroot : 1 < c.root) :
    ∃ (w : ExponentWord) (d : RawCycle w),
      w ≠ [] ∧
      (∀ e ∈ w, 0 < e) ∧
      expandBinary w = true :: bs ∧
      totalExponent w = (true :: bs).length ∧
      w.length = (true :: bs).count true ∧
      d.root = c.root ∧
      1 < d.root ∧ 0 < determinant w ∧
      w.length < totalExponent w ∧
      totalExponent w < 2 * w.length := by
  obtain ⟨w, d, hw, hpos, hex, hlen, hcount, hsame⟩ :=
    c.toRaw_of_odd_start
  have hdroot : 1 < d.root := by rw [hsame]; exact hroot
  have hD : 0 < determinant w :=
    d.det_positive_of_positive_root hw (by omega)
  obtain ⟨hlo, hhi⟩ := d.strict_strip_of_root_gt_one hw hdroot
  exact ⟨w, d, hw, hpos, hex, hlen, hcount, hsame,
    hdroot, hD, hlo, hhi⟩


/-- Rotate an arbitrary-root original binary closed path to a selected odd
branch, retaining the actual PREFIX physical state and chronological suffix.
The rotated source is obtained by suffix/prefix concatenation, not by a
numerical fixed point or a new unrelated existential orbit. -/
theorem BinaryCycle.rotateToOddSplit {a b : List Bool}
    (c : BinaryCycle (a ++ (true :: b))) :
    ∃ (y : ℤ) (c' : BinaryCycle (true :: (b ++ a))),
      BinaryPath a c.root y ∧ c'.root = y := by
  obtain ⟨y, hbefore, hafter⟩ :=
    BinaryPath.split (a := a) (b := true :: b) c.path
  have hclosed : BinaryPath (true :: (b ++ a)) y y := by
    have hcat : BinaryPath ((true :: b) ++ a) y y :=
      hafter.append hbefore
    simpa only [List.cons_append] using hcat
  exact ⟨y, ⟨y, hclosed⟩, hbefore, rfl⟩

/-- Any original binary integer cycle containing a true bit (not necessarily
rooted at an odd branch) has an ACTUAL rotated odd-to-odd RawCycle.
The rotation explicitly retains the original prefix Path, physical cut y,
exact original binary length and odd count. This theorem DOES NOT assert
least period or infer y>1 from positivity or printed length.

When the original binary root is positive, the same physical cut and derived
RawCycle are positive and satisfy D>0; signed original paths remain distinct. -/
theorem BinaryCycle.toRaw_at_some_odd {bits : List Bool}
    (c : BinaryCycle bits) (hodd : true ∈ bits) :
    ∃ (a b : List Bool) (y : ℤ) (w : ExponentWord) (d : RawCycle w),
      bits = a ++ (true :: b) ∧
      BinaryPath a c.root y ∧
      d.root = y ∧
      w ≠ [] ∧
      (∀ e ∈ w, 0 < e) ∧
      expandBinary w = true :: (b ++ a) ∧
      totalExponent w = bits.length ∧
      w.length = bits.count true ∧
      (0 < c.root → 0 < d.root ∧ 0 < determinant w) := by
  obtain ⟨a, b, hbits⟩ := binary_word_true_split hodd
  let c0 : BinaryCycle (a ++ (true :: b)) :=
    ⟨c.root, by rw [← hbits]; exact c.path⟩
  obtain ⟨y, c1, hbefore, hcut⟩ := c0.rotateToOddSplit
  obtain ⟨w, d, hw, hpos, hex, hE, hu, hsame⟩ :=
    c1.toRaw_of_odd_start
  have hlen : (true :: (b ++ a)).length = bits.length := by
    rw [hbits]
    simp only [List.length_cons, List.length_append]
    omega
  have hcount : (true :: (b ++ a)).count true = bits.count true := by
    rw [hbits]
    simp [List.count_append, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc]
  refine ⟨a, b, y, w, d, hbits, hbefore, hsame.trans hcut,
    hw, hpos, hex, hE.trans hlen, hu.trans hcount, ?_⟩
  intro hc
  have hy : 0 < y := hbefore.end_positive hc
  have hdroot : 0 < d.root := by
    simpa only [hsame, hcut] using hy
  exact ⟨hdroot, d.det_positive_of_positive_root hw hdroot⟩



/-- A binary itinerary has a unique physical endpoint from a fixed integer
initial state; thus a claimed source prefix witness must equal the actual cut
state found by splitting the original cycle. There is no re-root ambiguity. -/
theorem BinaryPath.endpoint_unique {bits : List Bool} {x y z : ℤ}
    (h : BinaryPath bits x y) (k : BinaryPath bits x z) : y = z := by
  induction h generalizing z with
  | nil _ =>
      cases k with
      | nil _ => rfl
  | @even bits x m y first rest ih =>
      cases k with
      | @even _ _ m' _ first' rest' =>
          have hsame : m = m' := by omega
          subst m'
          exact ih rest'
  | @odd bits x m y first rest ih =>
      cases k with
      | @odd _ _ m' _ first' rest' =>
          have hsame : m = m' := by omega
          subst m'
          exact ih rest'

/-- At an explicitly supplied genuine ODD source cut y>1, transport the
same original binary cycle into a nontrivial positive-letter RawCycle
rooted at EXACTLY y, retaining n, u and the strict strip. The choice of
a,b,y is an actual source witness: endpoint uniqueness proves it agrees
with the state obtained from the original closed path. No assumption
about least period or original (possibly even-phase) root is smuggled in.

This restricted theorem exposes the remaining source guard precisely:
a nontrivial original cycle must justify 1<y at the chosen physical odd
phase, not merely that some arbitrary original binary root exceeds one. -/
theorem BinaryCycle.toNontrivialRaw_at_odd_cut {bits : List Bool}
    (c : BinaryCycle bits) (a b : List Bool) (y : ℤ)
    (hbits : bits = a ++ (true :: b))
    (hsource : BinaryPath a c.root y) (hy : 1 < y) :
    ∃ (w : ExponentWord) (d : RawCycle w),
      w ≠ [] ∧
      (∀ e ∈ w, 0 < e) ∧
      expandBinary w = true :: (b ++ a) ∧
      totalExponent w = bits.length ∧
      w.length = bits.count true ∧
      d.root = y ∧
      1 < d.root ∧
      0 < determinant w ∧
      w.length < totalExponent w ∧
      totalExponent w < 2 * w.length := by
  let c0 : BinaryCycle (a ++ (true :: b)) :=
    ⟨c.root, by rw [← hbits]; exact c.path⟩
  obtain ⟨y', c1, hprefix, hcut⟩ := c0.rotateToOddSplit
  have hsameCut : y' = y :=
    BinaryPath.endpoint_unique hprefix hsource
  have hc1root : 1 < c1.root := by
    rw [hcut, hsameCut]
    exact hy
  obtain ⟨w, d, hw, hpos, hex, hE, hu, hsame, hdroot, hD, hlo, hhi⟩ :=
    c1.toNontrivialRaw_of_odd_start hc1root
  have hlen : (true :: (b ++ a)).length = bits.length := by
    rw [hbits]
    simp only [List.length_cons, List.length_append]
    omega
  have hcount : (true :: (b ++ a)).count true = bits.count true := by
    rw [hbits]
    simp [List.count_append, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc]
  refine ⟨w, d, hw, hpos, hex, hE.trans hlen, hu.trans hcount,
    ?_, hdroot, hD, hlo, hhi⟩
  calc
    d.root = c1.root := hsame
    _ = y' := hcut
    _ = y := hsameCut



/-- If an actual binary integer path has NO odd bit, each positive even
branch strictly decreases its physical state. Thus any nonempty positive
all-even binary path ends strictly below its original source. The nil
case intentionally allows equal endpoints. -/
theorem BinaryPath.no_true_decreases {bits : List Bool} {x z : ℤ}
    (h : BinaryPath bits x z) :
    true ∉ bits → 0 < x → z ≤ x ∧ (bits ≠ [] → z < x) := by
  induction h with
  | nil x =>
      intro _ _
      constructor
      · exact le_rfl
      · intro hne
        exact (hne rfl).elim
  | @even bits x m z step rest ih =>
      intro hno hx
      have htail : true ∉ bits := by
        intro h
        apply hno
        simp [h]
      have hm : 0 < m := by omega
      obtain ⟨hle, _⟩ := ih htail hm
      constructor
      · omega
      · intro _
        omega
  | @odd bits x m z step rest ih =>
      intro hno _
      exact (hno (by simp)).elim

/-- A nonempty positive ORIGINAL binary integer cycle necessarily traverses
an odd branch. Without this lemma the general binary-to-RawCycle adapter
requires an extra explicit true-bit occurrence. The only all-even periodic
integer state is zero; the empty path stays separate. -/
theorem BinaryCycle.odd_present_of_nonempty_positive {bits : List Bool}
    (c : BinaryCycle bits) (hne : bits ≠ []) (hroot : 0 < c.root) :
    true ∈ bits := by
  by_contra hno
  have hstrict : c.root < c.root :=
    (c.path.no_true_decreases hno hroot).2 hne
  exact (lt_irrefl c.root) hstrict

/-- Source-to-positive odd-step RawCycle without an extraneous odd-bit guard:
any nonempty positive binary closed integer path supplies an odd physical
phase. Rotate there, compress every original bit in chronology, and retain
that exact original binary root via the supplied source prefix Path.
The claimed n/u are PRINTED source length/one-count; least period is separate.
An arbitrary original positive binary root >1 still does not imply the
rotated odd root >1 (counterexample: 2 → 1 → 2). -/
theorem BinaryCycle.toPositiveRaw_of_nonempty {bits : List Bool}
    (c : BinaryCycle bits) (hne : bits ≠ []) (hroot : 0 < c.root) :
    ∃ (a b : List Bool) (y : ℤ) (w : ExponentWord) (d : RawCycle w),
      bits = a ++ (true :: b) ∧
      BinaryPath a c.root y ∧
      d.root = y ∧
      w ≠ [] ∧
      (∀ e ∈ w, 0 < e) ∧
      expandBinary w = true :: (b ++ a) ∧
      totalExponent w = bits.length ∧
      w.length = bits.count true ∧
      0 < d.root ∧ 0 < determinant w := by
  have hodd : true ∈ bits :=
    c.odd_present_of_nonempty_positive hne hroot
  obtain ⟨a, b, y, w, d, hbits, hbefore, hsame,
      hw, hpos, hex, hE, hu, hpositive⟩ :=
    c.toRaw_at_some_odd hodd
  obtain ⟨hdroot, hD⟩ := hpositive hroot
  exact ⟨a, b, y, w, d, hbits, hbefore, hsame,
    hw, hpos, hex, hE, hu, hdroot, hD⟩



end Cycles
end CollatzCandidates

/-! LCYCLE1/06 candidate principal axiom queries: no output claimed until Lean runs. -/
#print axioms CollatzCandidates.Cycles.determinant_ne_zero_of_positive_letters
#print axioms CollatzCandidates.Cycles.Path.of_divisible_split
#print axioms CollatzCandidates.Cycles.RawCycle.exists_of_one_root
#print axioms CollatzCandidates.Cycles.RawCycle.root_unique
#print axioms CollatzCandidates.Cycles.odd_source_of_positive_exponent
#print axioms CollatzCandidates.Cycles.RawCycle.root_odd_of_positive_letters
#print axioms CollatzCandidates.Cycles.exact_power_of_odd_successor
#print axioms CollatzCandidates.Cycles.RawCycle.det_positive_of_positive_root
#print axioms CollatzCandidates.Cycles.Path.first_source_odd
#print axioms CollatzCandidates.Cycles.RawCycle.first_edge_exact
#print axioms CollatzCandidates.Cycles.RawCycle.root_positive_iff_det_positive
#print axioms CollatzCandidates.Cycles.RawCycle.exists_positive_of_one_root

/-! New source-only axiom requests; results require Lean compilation. -/
#print axioms CollatzCandidates.Cycles.Path.end_positive
#print axioms CollatzCandidates.Cycles.Path.edge_at_split_odd_exact
#print axioms CollatzCandidates.Cycles.Path.edge_at_split_positive_odd_exact
#print axioms CollatzCandidates.Cycles.RawCycle.all_edges_positive_odd_exact
#print axioms CollatzCandidates.Cycles.Path.upper_power_le
#print axioms CollatzCandidates.Cycles.Path.upper_power_lt_of_start_gt_one
#print axioms CollatzCandidates.Cycles.RawCycle.two_pow_lt_four_pow
#print axioms CollatzCandidates.Cycles.RawCycle.strict_strip_of_root_gt_one
#print axioms CollatzCandidates.Cycles.RawCycle.exists_nontrivial_strip_of_one_root

/-! LCYCLE2 binary-source adapter candidate principal axiom requests. -/
#print axioms CollatzCandidates.Cycles.BinaryPath.split
#print axioms CollatzCandidates.Cycles.decodeAfterOdd_expand
#print axioms CollatzCandidates.Cycles.expandBinary_length
#print axioms CollatzCandidates.Cycles.expandBinary_count_ones
#print axioms CollatzCandidates.Cycles.BinaryPath.zeros_power
#print axioms CollatzCandidates.Cycles.BinaryPath.one_block
#print axioms CollatzCandidates.Cycles.BinaryPath.toRaw
#print axioms CollatzCandidates.Cycles.BinaryCycle.toRaw_of_odd_start
#print axioms CollatzCandidates.Cycles.BinaryCycle.toNontrivialRaw_of_odd_start

/-! LCYCLE2 arbitrary-start physical rerooting candidate axiom requests. -/
#print axioms CollatzCandidates.Cycles.BinaryPath.append
#print axioms CollatzCandidates.Cycles.BinaryPath.end_positive
#print axioms CollatzCandidates.Cycles.binary_word_true_split
#print axioms CollatzCandidates.Cycles.BinaryCycle.rotateToOddSplit
#print axioms CollatzCandidates.Cycles.BinaryCycle.toRaw_at_some_odd

/-! LCYCLE2 same-source-cut nontriviality axiom requests. -/
#print axioms CollatzCandidates.Cycles.BinaryPath.endpoint_unique
#print axioms CollatzCandidates.Cycles.BinaryCycle.toNontrivialRaw_at_odd_cut

/-! LCYCLE2 source-positive/no all-even cycle axiom queries. -/
#print axioms CollatzCandidates.Cycles.BinaryPath.no_true_decreases
#print axioms CollatzCandidates.Cycles.BinaryCycle.odd_present_of_nonempty_positive
#print axioms CollatzCandidates.Cycles.BinaryCycle.toPositiveRaw_of_nonempty
