import CollatzCandidates.Profiles
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

/-!
# IAQH quotient mass and automatic content on the actual shared word

LARCH1 candidate r1, 2026-10-10. STATUS: UNCOMPILED.
No Lean build, kernel replay, axiom audit or independent semantic acceptance
has been performed on these bytes. Author-side source/API checks are distinct
from kernel verification and the board's independent review route.

Source baseline: 02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf,
IA-quotient-closure-results.md common context and IAQH-R2.1--R2.2,
blob 85598188154b393be9d1f909d176c4260e6ef9f8.
Shared Words: LWORD1 r2 commit 80216a2640d5183ed1136231342f23c7b6c42f6b,
blob f2d07fd4baa8c4f7acb49f2dfde7f375f88ee478.
Profiles is the exact module supplied in the same LARCH1 delivery; its pin and
all package-relative paths are recorded in the owned work file.

The finite-sum bridge proves the expansion of Words.numerator itself.
The baseline numerator evaluates that same function on the actual zero-height
word. No alternative word carrier or independent numerator is defined.
The geometric telescope proves the additive mass balance; the height bounds
and profileCellSubtractionsExact justify every occupied source cell exponent.

Automatic content follows from the stronger statement Q divides rho + D,
using the explicit determinant balance and requiring no integer realization.
Positive length and positive determinant are separate premises at their uses.
No modular-inverse, primitive-period, basin or exclusion theorem is claimed.
-/

open scoped BigOperators

namespace CollatzCandidates.QuotientArithmetic

/-- One downward geometric step, expressed without subtraction of powers. -/
theorem cellStepBalance (a t q h : ℕ) (hq : h + 1 ≤ q) :
    2 ^ (t + a * (q - (h + 1))) +
      (2 ^ a - 1) * 2 ^ (t + a * (q - (h + 1))) =
    2 ^ (t + a * (q - h)) := by
  have hq' : q - h = q - (h + 1) + 1 := by omega
  have htwo : (2 ^ a - 1) + 1 = (2 : ℕ) ^ a := by
    have hpos := Nat.two_pow_pos a
    omega
  calc
    2 ^ (t + a * (q - (h + 1))) +
        (2 ^ a - 1) * 2 ^ (t + a * (q - (h + 1))) =
        2 ^ (t + a * (q - (h + 1))) * ((2 ^ a - 1) + 1) := by ring
    _ = 2 ^ (t + a * (q - (h + 1))) * 2 ^ a := by rw [htwo]
    _ = 2 ^ ((t + a * (q - (h + 1))) + a) := by
      exact (Nat.pow_add 2 (t + a * (q - (h + 1))) a).symm
    _ = 2 ^ (t + a * (q - h)) := by
      rw [hq']
      congr 1
      ring

/-- IAQH-R2.2's geometric telescope for one time coordinate. -/
theorem cellRowBalance (a t q H : ℕ) : H ≤ q →
    2 ^ (t + a * (q - H)) +
      (2 ^ a - 1) *
        (∑ h ∈ Finset.range H, 2 ^ (t + a * (q - (h + 1)))) =
    2 ^ (t + a * q) := by
  induction H with
  | zero =>
      intro _
      simp
  | succ H ih =>
      intro hH
      rw [Finset.sum_range_succ]
      calc
        2 ^ (t + a * (q - (H + 1))) +
            (2 ^ a - 1) *
              ((∑ h ∈ Finset.range H, 2 ^ (t + a * (q - (h + 1)))) +
                2 ^ (t + a * (q - (H + 1)))) =
            (2 ^ (t + a * (q - (H + 1))) +
              (2 ^ a - 1) * 2 ^ (t + a * (q - (H + 1)))) +
              (2 ^ a - 1) *
                (∑ h ∈ Finset.range H, 2 ^ (t + a * (q - (h + 1)))) := by
                  ring
        _ = 2 ^ (t + a * (q - H)) +
              (2 ^ a - 1) *
                (∑ h ∈ Finset.range H, 2 ^ (t + a * (q - (h + 1)))) := by
                  rw [cellStepBalance a t q H hH]
        _ = 2 ^ (t + a * q) := ih (by omega)

/-- IAQH-R2.2 mass identity after the shared numerator's prefix expansion.
The only profile hypothesis needed by this arithmetic step is the proved bound.
-/
theorem weightedMassBalance (u a : ℕ) (q H : ℕ → ℕ)
    (hH : ∀ t, t < u → H t ≤ q t) :
    (∑ t ∈ Finset.range u,
      2 ^ (t + a * (q t - H t)) * 3 ^ (u - 1 - t)) +
      (2 ^ a - 1) *
        (∑ t ∈ Finset.range u, ∑ h ∈ Finset.range (H t),
          2 ^ (t + a * (q t - (h + 1))) * 3 ^ (u - 1 - t)) =
    ∑ t ∈ Finset.range u,
      2 ^ (t + a * q t) * 3 ^ (u - 1 - t) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro t ht
  calc
    2 ^ (t + a * (q t - H t)) * 3 ^ (u - 1 - t) +
        (2 ^ a - 1) *
          (∑ h ∈ Finset.range (H t),
            2 ^ (t + a * (q t - (h + 1))) * 3 ^ (u - 1 - t)) =
        (2 ^ (t + a * (q t - H t)) +
          (2 ^ a - 1) *
            (∑ h ∈ Finset.range (H t),
              2 ^ (t + a * (q t - (h + 1))))) * 3 ^ (u - 1 - t) := by
                simp only [add_mul, mul_assoc, Finset.sum_mul]
    _ = 2 ^ (t + a * q t) * 3 ^ (u - 1 - t) := by
      rw [cellRowBalance a t (q t) (H t)
        (hH t (Finset.mem_range.mp ht))]

/-- Positivity is independent of the exponent size; source nontruncation is
separately supplied by h+1 <= H_t <= q_t and t < u. -/
theorem cellWeightPositive (a u t q h : ℕ) :
    0 < 2 ^ (t + a * (q - (h + 1))) * 3 ^ (u - 1 - t) := by
  have hthree : ∀ j : ℕ, 0 < (3 : ℕ) ^ j := by
    intro j
    induction j with
    | zero => decide
    | succ j ih =>
        rw [pow_succ]
        omega
  exact Nat.mul_pos (Nat.two_pow_pos _) (hthree _)

/-- The elementary 2--3 geometric identity in additive natural-number form. -/
theorem twoThreeSumBalance (u : ℕ) :
    (∑ t ∈ Finset.range u, 2 ^ t * 3 ^ (u - 1 - t)) + 2 ^ u =
    (3 : ℕ) ^ u := by
  induction u with
  | zero => simp
  | succ u ih =>
      have hsum :
          (∑ t ∈ Finset.range u, 2 ^ t * 3 ^ (u + 1 - 1 - t)) =
          3 * (∑ t ∈ Finset.range u, 2 ^ t * 3 ^ (u - 1 - t)) := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro t ht
        have ht' := Finset.mem_range.mp ht
        have he : u + 1 - 1 - t = (u - 1 - t) + 1 := by omega
        rw [he, pow_succ]
        ring
      rw [Finset.sum_range_succ, hsum]
      simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, mul_one, pow_succ]
      calc
        3 * (∑ t ∈ Finset.range u, 2 ^ t * 3 ^ (u - 1 - t)) + 2 ^ u +
            2 ^ u * 2 =
            3 * ((∑ t ∈ Finset.range u, 2 ^ t * 3 ^ (u - 1 - t)) + 2 ^ u) := by
              ring
        _ = 3 * 3 ^ u := by rw [ih]
        _ = 3 ^ u * 3 := by ring

/-- Stronger than automatic gcd content: Q divides rho+D for any nonnegative
quotient prefix offsets. This is an arithmetic lemma, not a new numerator def.

For the reconstructed profile use r_t = q_t-H_t, after proving its prefix
formula; for its quotient-mechanical baseline use r_t = q_t.
-/
theorem mersenneDividesNumeratorAddDeterminant (u a k D : ℕ)
    (r : ℕ → ℕ) (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    (2 ^ a - 1) ∣
      ((∑ t ∈ Finset.range u,
        2 ^ (t + a * r t) * 3 ^ (u - 1 - t)) + D) := by
  let p : ℕ := ∑ t ∈ Finset.range u, 2 ^ t * 3 ^ (u - 1 - t)
  let total : ℕ := ∑ t ∈ Finset.range u, ∑ h ∈ Finset.range (r t),
    2 ^ (t + a * (r t - (h + 1))) * 3 ^ (u - 1 - t)
  let tail : ℕ := ∑ h ∈ Finset.range k, 2 ^ (u + a * (k - (h + 1)))
  have hp : p + 2 ^ u = (3 : ℕ) ^ u := twoThreeSumBalance u
  have hrho : p + (2 ^ a - 1) * total =
      ∑ t ∈ Finset.range u,
        2 ^ (t + a * r t) * 3 ^ (u - 1 - t) := by
    simpa only [p, total, Nat.sub_self, Nat.mul_zero, Nat.add_zero] using
      weightedMassBalance u a r r (fun _ _ => Nat.le_refl _)
  have htail : 2 ^ u + (2 ^ a - 1) * tail = (2 : ℕ) ^ (u + a * k) := by
    simpa only [tail, Nat.sub_self, Nat.mul_zero, Nat.add_zero] using
      cellRowBalance a u k k (Nat.le_refl _)
  have hdp : D + p = (2 ^ a - 1) * tail := by omega
  refine ⟨total + tail, ?_⟩
  calc
    (∑ t ∈ Finset.range u,
        2 ^ (t + a * r t) * 3 ^ (u - 1 - t)) + D =
        (p + (2 ^ a - 1) * total) + D := by rw [hrho]
    _ = (D + p) + (2 ^ a - 1) * total := by ring
    _ = (2 ^ a - 1) * tail + (2 ^ a - 1) * total := by rw [hdp]
    _ = (2 ^ a - 1) * (total + tail) := by ring

/-- Automatic content for any common divisor of D and Q. Instantiate twice,
at the actual profile offsets and at the baseline, to obtain IAQH-R2.2. -/
theorem commonDivisorContent (u a k D C : ℕ) (r : ℕ → ℕ)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k))
    (hCD : C ∣ D) (hCQ : C ∣ 2 ^ a - 1) :
    C ∣ ∑ t ∈ Finset.range u,
      2 ^ (t + a * r t) * 3 ^ (u - 1 - t) := by
  apply (Nat.dvd_add_iff_left hCD).mpr
  exact Nat.dvd_trans hCQ
    (mersenneDividesNumeratorAddDeterminant u a k D r hdet)

/-- No valuation theory is needed for IAQH-R2.2's normalized coprimality. -/
theorem reducedFactorsCoprime (D Q : ℕ) (hD : 0 < D) :
    Nat.Coprime (Q / Nat.gcd D Q) (D / Nat.gcd D Q) := by
  change Nat.gcd (Q / Nat.gcd D Q) (D / Nat.gcd D Q) = 1
  exact (Nat.gcd_comm _ _).trans
    (Nat.gcd_div_gcd_div_gcd_of_pos_left hD)

/-- Taking a nonzero prefix of a chronological cons word includes its head. -/
theorem wordsPrefixConsSucc (e : ℕ) (w : Words.ExponentWord) (t : ℕ) :
    Words.prefixExponent (e :: w) (t + 1) =
      e + Words.prefixExponent w t := by
  simp only [Words.prefixExponent, List.take_succ_cons,
    Words.totalExponent_cons]

/-- The peer's recursive evaluator is the finite chronological prefix sum.
The accumulated prefix is generalized so that cons induction changes it from
p to p+e without changing the numerator convention. -/
theorem wordsPrefixWeightedSum_eq_range (p : ℕ) (w : Words.ExponentWord) :
    Words.prefixWeightedSum p w =
      ∑ t ∈ Finset.range w.length,
        2 ^ (p + Words.prefixExponent w t) * 3 ^ (w.length - 1 - t) := by
  induction w generalizing p with
  | nil =>
      simp [Words.prefixWeightedSum]
  | cons e es ih =>
      have hshift :
          (∑ t ∈ Finset.range es.length,
            2 ^ ((p + e) + Words.prefixExponent es t) *
              3 ^ (es.length - 1 - t)) =
          ∑ t ∈ Finset.range es.length,
            2 ^ (p + Words.prefixExponent (e :: es) (t + 1)) *
              3 ^ ((e :: es).length - 1 - (t + 1)) := by
        apply Finset.sum_congr rfl
        intro t _ht
        have hlen :
            (e :: es).length - 1 - (t + 1) = es.length - 1 - t := by
          simp only [List.length_cons]
          omega
        rw [wordsPrefixConsSucc, hlen]
        simp only [Nat.add_assoc]
      calc
        Words.prefixWeightedSum p (e :: es) =
            3 ^ es.length * 2 ^ p + Words.prefixWeightedSum (p + e) es := rfl
        _ = 3 ^ es.length * 2 ^ p +
            (∑ t ∈ Finset.range es.length,
              2 ^ ((p + e) + Words.prefixExponent es t) *
                3 ^ (es.length - 1 - t)) := by
              rw [ih]
        _ = (∑ t ∈ Finset.range es.length,
              2 ^ (p + Words.prefixExponent (e :: es) (t + 1)) *
                3 ^ ((e :: es).length - 1 - (t + 1))) +
            2 ^ (p + Words.prefixExponent (e :: es) 0) *
              3 ^ ((e :: es).length - 1 - 0) := by
              rw [← hshift]
              simp only [Words.prefixExponent_zero, Nat.add_zero,
                List.length_cons, Nat.add_sub_cancel, Nat.sub_zero]
              ac_rfl
        _ = ∑ t ∈ Finset.range (e :: es).length,
              2 ^ (p + Words.prefixExponent (e :: es) t) *
                3 ^ ((e :: es).length - 1 - t) := by
              symm
              simpa only [List.length_cons] using
                (Finset.sum_range_succ'
                  (fun t : ℕ =>
                    2 ^ (p + Words.prefixExponent (e :: es) t) *
                      3 ^ ((e :: es).length - 1 - t)) es.length)

/-- The literal finite-sum expression consumed by quotient arithmetic is the
single shared Words.numerator, including the empty-word convention. -/
theorem wordsNumerator_eq_range (w : Words.ExponentWord) :
    Words.numerator w =
      ∑ t ∈ Finset.range w.length,
        2 ^ Words.prefixExponent w t * 3 ^ (w.length - 1 - t) := by
  rw [Words.numerator_eq_closed_sum]
  simpa only [Nat.zero_add] using wordsPrefixWeightedSum_eq_range 0 w

/-- Every nonempty chronological word has a positive numerator, without any
positivity assumption on its exponents and without assuming cycle integrality. -/
theorem wordsNumeratorPositive (w : Words.ExponentWord) (hw : w ≠ []) :
    0 < Words.numerator w := by
  cases w with
  | nil => exact False.elim (hw rfl)
  | cons e es =>
      rw [Words.numerator_cons]
      have hthree : 0 < (3 : ℕ) ^ es.length := Nat.pow_pos (by decide)
      omega

open ProfileKernel

/-- The literal source cell mass, with source heights 1 through H_t written
as h+1 for h in range (H t). The time-zero row is empty for a legal profile. -/
def weightedMass (u a k : ℕ) (H : ℕ → ℕ) : ℕ :=
  ∑ t ∈ Finset.range u, ∑ h ∈ Finset.range (H t),
    2 ^ (t + a * (floorQ u k t - (h + 1))) * 3 ^ (u - 1 - t)

/-- The quotient-mechanical baseline is an actual shared chronological word. -/
def baselineWord (u a k : ℕ) : Words.ExponentWord :=
  wordFromHeight u a k (fun _ => 0)

/-- A name for the shared numerator evaluated on the baseline word. -/
def baselineNumerator (u a k : ℕ) : ℕ :=
  Words.numerator (baselineWord u a k)

/-- The source determinant, interpreted in Nat. The balance and positivity
lemmas below record the hypotheses under which subtraction is untruncated. -/
def positiveDeterminant (u a k : ℕ) : ℕ :=
  2 ^ (u + a * k) - 3 ^ u

theorem positiveDeterminant_balance (u a k : ℕ)
    (hpow : 3 ^ u ≤ (2 : ℕ) ^ (u + a * k)) :
    positiveDeterminant u a k + 3 ^ u = 2 ^ (u + a * k) := by
  unfold positiveDeterminant
  exact Nat.sub_add_cancel hpow

theorem positiveDeterminant_positive (u a k : ℕ)
    (hpow : 3 ^ u < (2 : ℕ) ^ (u + a * k)) :
    0 < positiveDeterminant u a k := by
  unfold positiveDeterminant
  omega

theorem baselineWord_length (u a k : ℕ) :
    (baselineWord u a k).length = u := by
  exact wordFromHeight_length u a k (fun _ => 0)

theorem baselineWord_legal {u a k : ℕ} (hu : 0 < u) (ha : 0 < a) :
    DivisorWordLegal u a k (baselineWord u a k) := by
  exact wordFromHeight_legal hu ha (zeroHeight_legal u k)

/-- The actual original word has the quotient-height numerator expansion. -/
theorem wordNumerator_eq_quotient_sum {u a k : ℕ} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w) :
    Words.numerator w =
      ∑ t ∈ Finset.range u,
        2 ^ (t + a * (floorQ u k t - wordHeight u a k w t)) *
          3 ^ (u - 1 - t) := by
  rw [wordsNumerator_eq_range, hw.1]
  apply Finset.sum_congr rfl
  intro t ht
  rw [wordHeight_prefix hu ha hw t (Nat.le_of_lt (Finset.mem_range.mp ht))]

/-- The constructed profile uses that same shared numerator and exponent
convention. No numeral evaluation is assumed by this adapter. -/
theorem profileNumerator_eq_quotient_sum {u a k : ℕ} {H : ℕ → ℕ}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H) :
    Words.numerator (wordFromHeight u a k H) =
      ∑ t ∈ Finset.range u,
        2 ^ (t + a * (floorQ u k t - H t)) * 3 ^ (u - 1 - t) := by
  rw [wordsNumerator_eq_range, wordFromHeight_length]
  apply Finset.sum_congr rfl
  intro t ht
  rw [wordFromHeight_prefix hu hH t (Nat.le_of_lt (Finset.mem_range.mp ht))]

theorem baselineNumerator_eq_sum {u a k : ℕ} (hu : 0 < u) :
    baselineNumerator u a k =
      ∑ t ∈ Finset.range u,
        2 ^ (t + a * floorQ u k t) * 3 ^ (u - 1 - t) := by
  change Words.numerator (wordFromHeight u a k (fun _ => 0)) = _
  simpa only [Nat.sub_zero] using
    (profileNumerator_eq_quotient_sum (a := a) hu (zeroHeight_legal u k))

/-- IAQH-R2.2 for the profile extracted from the original legal word. -/
theorem wordMassBalance {u a k : ℕ} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w) :
    Words.numerator w + (2 ^ a - 1) *
        weightedMass u a k (wordHeight u a k w) = baselineNumerator u a k := by
  rw [wordNumerator_eq_quotient_sum hu ha hw, baselineNumerator_eq_sum hu]
  exact weightedMassBalance u a (floorQ u k) (wordHeight u a k w)
    (fun t ht => wordHeight_bound hu ha hw t (Nat.le_of_lt ht))

/-- IAQH-R2.2 for every legal height profile reconstructed as a shared word. -/
theorem profileMassBalance {u a k : ℕ} {H : ℕ → ℕ}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H) :
    Words.numerator (wordFromHeight u a k H) +
        (2 ^ a - 1) * weightedMass u a k H = baselineNumerator u a k := by
  rw [profileNumerator_eq_quotient_sum hu hH, baselineNumerator_eq_sum hu]
  exact weightedMassBalance u a (floorQ u k) H (fun t ht =>
    height_le_quotient (floorQ_zero u k)
      (fun s _ => floorC_balance hu k s) hH t (Nat.le_of_lt ht))

/-- The baseline has no occupied source cells. -/
theorem weightedMass_zeroHeight (u a k : ℕ) :
    weightedMass u a k (fun _ => 0) = 0 := by
  simp [weightedMass]

/-- The stronger automatic-content congruence on an actual original word. -/
theorem wordMersenneContent {u a k D : ℕ} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    (2 ^ a - 1) ∣ Words.numerator w + D := by
  rw [wordNumerator_eq_quotient_sum hu ha hw]
  exact mersenneDividesNumeratorAddDeterminant u a k D
    (fun t => floorQ u k t - wordHeight u a k w t) hdet

theorem profileMersenneContent {u a k D : ℕ} {H : ℕ → ℕ}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    (2 ^ a - 1) ∣ Words.numerator (wordFromHeight u a k H) + D := by
  rw [profileNumerator_eq_quotient_sum hu hH]
  exact mersenneDividesNumeratorAddDeterminant u a k D
    (fun t => floorQ u k t - H t) hdet

theorem baselineMersenneContent {u a k D : ℕ} (hu : 0 < u)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    (2 ^ a - 1) ∣ baselineNumerator u a k + D := by
  rw [baselineNumerator_eq_sum hu]
  exact mersenneDividesNumeratorAddDeterminant u a k D (floorQ u k) hdet

/-- Automatic common content, with both divisor premises explicit. -/
theorem wordCommonContent {u a k D C : ℕ} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k))
    (hCD : C ∣ D) (hCQ : C ∣ 2 ^ a - 1) :
    C ∣ Words.numerator w := by
  apply (Nat.dvd_add_iff_left hCD).mpr
  exact Nat.dvd_trans hCQ (wordMersenneContent hu ha hw hdet)

theorem profileCommonContent {u a k D C : ℕ} {H : ℕ → ℕ}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k))
    (hCD : C ∣ D) (hCQ : C ∣ 2 ^ a - 1) :
    C ∣ Words.numerator (wordFromHeight u a k H) := by
  apply (Nat.dvd_add_iff_left hCD).mpr
  exact Nat.dvd_trans hCQ (profileMersenneContent hu hH hdet)

theorem baselineCommonContent {u a k D C : ℕ} (hu : 0 < u)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k))
    (hCD : C ∣ D) (hCQ : C ∣ 2 ^ a - 1) :
    C ∣ baselineNumerator u a k := by
  apply (Nat.dvd_add_iff_left hCD).mpr
  exact Nat.dvd_trans hCQ (baselineMersenneContent hu hdet)

/-- IAQH-R2.2's specified C = gcd(D, 2^a-1), on the original word. -/
theorem wordGcdContent {u a k D : ℕ} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    Nat.gcd D (2 ^ a - 1) ∣ Words.numerator w := by
  exact wordCommonContent hu ha hw hdet
    (Nat.gcd_dvd_left D (2 ^ a - 1)) (Nat.gcd_dvd_right D (2 ^ a - 1))

theorem profileGcdContent {u a k D : ℕ} {H : ℕ → ℕ}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    Nat.gcd D (2 ^ a - 1) ∣ Words.numerator (wordFromHeight u a k H) := by
  exact profileCommonContent hu hH hdet
    (Nat.gcd_dvd_left D (2 ^ a - 1)) (Nat.gcd_dvd_right D (2 ^ a - 1))

theorem baselineGcdContent {u a k D : ℕ} (hu : 0 < u)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    Nat.gcd D (2 ^ a - 1) ∣ baselineNumerator u a k := by
  exact baselineCommonContent hu hdet
    (Nat.gcd_dvd_left D (2 ^ a - 1)) (Nat.gcd_dvd_right D (2 ^ a - 1))

/-- Positive length suffices for the original shared numerator. -/
theorem legalWordNumeratorPositive {u a k : ℕ} {w : Words.ExponentWord}
    (hu : 0 < u) (hw : DivisorWordLegal u a k w) :
    0 < Words.numerator w := by
  apply wordsNumeratorPositive w
  intro hnil
  have hlen := hw.1
  rw [hnil] at hlen
  simp only [List.length_nil] at hlen
  omega

/-- Positivity for the actual constructed word needs no legality hypothesis. -/
theorem profileNumeratorPositive {u a k : ℕ} (hu : 0 < u) (H : ℕ → ℕ) :
    0 < Words.numerator (wordFromHeight u a k H) := by
  apply wordsNumeratorPositive (wordFromHeight u a k H)
  intro hnil
  have hlen := wordFromHeight_length u a k H
  rw [hnil] at hlen
  simp only [List.length_nil] at hlen
  omega

theorem baselineNumeratorPositive {u a k : ℕ} (hu : 0 < u) :
    0 < baselineNumerator u a k := by
  exact profileNumeratorPositive (a := a) (k := k) hu (fun _ => 0)

/-- Both natural subtractions in an occupied source cell are exact. This
connects the written Nat exponents to the source integer exponents. -/
theorem profileCellSubtractionsExact {u k : Nat} {H : Nat → Nat}
    (hu : 0 < u) (hH : ProfileKernel.HeightLegal u (ProfileKernel.floorC u k) H)
    (t h : Nat) (ht : t < u) (hh : h < H t) :
    (ProfileKernel.floorQ u k t - (h + 1)) + (h + 1) =
        ProfileKernel.floorQ u k t ∧
      (u - 1 - t) + t + 1 = u := by
  have hbound := ProfileKernel.height_le_quotient
    (ProfileKernel.floorQ_zero u k)
    (fun j _ => ProfileKernel.floorC_balance hu k j) hH t (Nat.le_of_lt ht)
  omega

/-- The supplied additive balance fixes D; it is not an extra free parameter. -/
theorem determinant_eq_of_balance (u a k D : Nat)
    (hdet : D + 3 ^ u = 2 ^ (u + a * k)) :
    D = positiveDeterminant u a k := by
  unfold positiveDeterminant
  omega

end CollatzCandidates.QuotientArithmetic
