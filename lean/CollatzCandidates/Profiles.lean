import CollatzCandidates.Words
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Ring
import Init.Data.List.Nat.Range
import Lean.Elab.Tactic.Omega

/-!
# IAQH-R1 profiles and the shared chronological word

LARCH1 candidate r2, 2026-10-10. STATUS: UNCOMPILED.
No Lean build, kernel replay, axiom audit or independent semantic acceptance
has been performed on these bytes. Internal author-side source/API review is
not independent acceptance. LCR1 owns integration and promotion.

Source baseline: 02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf,
IA-quotient-closure-results.md common context and IAQH-R1,
blob 85598188154b393be9d1f909d176c4260e6ef9f8.
Exact shared Words dependency: LWORD1 r2 commit
80216a2640d5183ed1136231342f23c7b6c42f6b,
blob f2d07fd4baa8c4f7acb49f2dfde7f375f88ee478.

The floor identities and finite arithmetic kernel are connected to the actual
Words.ExponentWord list and its prefixExponent. The two inverse maps recover
the literal original list and all height coordinates t <= u. Values of an
arbitrary Nat-valued height function after u are outside this finite domain;
no equality of those unused tails or global function-space Equiv is asserted.

DivisorWordLegal records only length, weight, positive divisible-gap letters
and the ordinary cut inequality. Height legality derives the quotient bound.
Neither domain assumes integer-cycle realization, exact gap gcd or least
period. The gcd-one qualifier is a separate theorem about the actual finite
coefficient list. General lemmas deliberately need less than the full positive
IAQH strip; the Boolean-increment result carries the extra slope assumption.

The r2 appendix computes the exact gap gcd and quotient count from the actual
word, derives their positivity and weight, and packages the supplied cut as
DivisorWordLegal. The r1 declaration bodies are unchanged. Their independent
semantic receipt is recorded separately; this added parameter delta needs its
own review. Raw-cycle positivity, strip and cut existence remain external.
-/

namespace CollatzCandidates.ProfileKernel
/-- The ordinary finite sum of the first `t` coefficient values. -/
def coefficientPrefix (b : Nat → Nat) : Nat → Nat
  | 0 => 0
  | t + 1 => coefficientPrefix b t + b t

@[simp] theorem coefficientPrefix_zero (b : Nat → Nat) :
    coefficientPrefix b 0 = 0 := rfl

@[simp] theorem coefficientPrefix_succ (b : Nat → Nat) (t : Nat) :
    coefficientPrefix b (t + 1) = coefficientPrefix b t + b t := rfl

/-- Forward coordinate formula, used only with the prefix bound proved below. -/
def heightOfCoefficients (q b : Nat → Nat) (t : Nat) : Nat :=
  q t - coefficientPrefix b t

/-- Inverse coordinate formula, used only with the height step bound. -/
def coefficientOfHeight (c H : Nat → Nat) (t : Nat) : Nat :=
  c t + H t - H (t + 1)

/-- Divisor-`a` coefficient legality after factoring out the floor adapter. -/
def CoefficientsLegal (u k : Nat) (q b : Nat → Nat) : Prop :=
  coefficientPrefix b u = k ∧
    ∀ t, t ≤ u → coefficientPrefix b t ≤ q t

/-- R1's height domain; natural-valued coordinates impose nonnegativity. -/
def HeightLegal (u : Nat) (c H : Nat → Nat) : Prop :=
  H 0 = 0 ∧ H u = 0 ∧ ∀ t, t < u → H (t + 1) ≤ H t + c t

/-- The forward subtraction is exact, including at both endpoints. -/
theorem forward_balance {u k : Nat} {q b : Nat → Nat}
    (hb : CoefficientsLegal u k q b) (t : Nat) (ht : t ≤ u) :
    heightOfCoefficients q b t + coefficientPrefix b t = q t := by
  have hbound := hb.2 t ht
  unfold heightOfCoefficients
  omega

/-- A legal coefficient profile gives a legal height profile. -/
theorem forward_legal {u k : Nat} {q c b : Nat → Nat}
    (hq0 : q 0 = 0) (hqu : q u = k)
    (hqstep : ∀ t, t < u → q (t + 1) = q t + c t)
    (hb : CoefficientsLegal u k q b) :
    HeightLegal u c (heightOfCoefficients q b) := by
  refine ⟨?_, ?_, ?_⟩
  · simp [heightOfCoefficients, hq0]
  · simp [heightOfCoefficients, hqu, hb.1]
  · intro t ht
    have hbound0 := hb.2 t (by omega)
    have hbound1 := hb.2 (t + 1) (by omega)
    have hq := hqstep t ht
    have hprefix := coefficientPrefix_succ b t
    unfold heightOfCoefficients
    omega

/-- First inverse: recovering coefficients from their forward heights. -/
theorem forward_then_backward {u k : Nat} {q c b : Nat → Nat}
    (hqstep : ∀ t, t < u → q (t + 1) = q t + c t)
    (hb : CoefficientsLegal u k q b) (t : Nat) (ht : t < u) :
    coefficientOfHeight c (heightOfCoefficients q b) t = b t := by
  have hbound0 := hb.2 t (by omega)
  have hbound1 := hb.2 (t + 1) (by omega)
  have hq := hqstep t ht
  have hprefix := coefficientPrefix_succ b t
  unfold coefficientOfHeight heightOfCoefficients
  omega

/-- The inverse subtraction is exactly the nonnegative step balance. -/
theorem recovered_step_balance {u : Nat} {c H : Nat → Nat}
    (hH : HeightLegal u c H) (t : Nat) (ht : t < u) :
    coefficientOfHeight c H t + H (t + 1) = H t + c t := by
  have hstep := hH.2.2 t ht
  unfold coefficientOfHeight
  omega

/-- Telescoping balance; the induction is valid at every boundary `t ≤ u`. -/
theorem recovered_prefix_balance {u : Nat} {q c H : Nat → Nat}
    (hq0 : q 0 = 0)
    (hqstep : ∀ t, t < u → q (t + 1) = q t + c t)
    (hH : HeightLegal u c H) :
    ∀ t, t ≤ u → coefficientPrefix (coefficientOfHeight c H) t + H t = q t := by
  intro t
  induction t with
  | zero =>
      intro ht
      simp only [coefficientPrefix_zero, Nat.zero_add]
      exact hH.1.trans hq0.symm
  | succ t ih =>
      intro ht
      have ht0 : t ≤ u := by omega
      have ht1 : t < u := by omega
      have hprev := ih ht0
      have hstep := recovered_step_balance hH t ht1
      have hq := hqstep t ht1
      have hprefix := coefficientPrefix_succ (coefficientOfHeight c H) t
      omega

/-- R1's stated height bound is a consequence of the step constraint. -/
theorem height_le_quotient {u : Nat} {q c H : Nat → Nat}
    (hq0 : q 0 = 0)
    (hqstep : ∀ t, t < u → q (t + 1) = q t + c t)
    (hH : HeightLegal u c H) (t : Nat) (ht : t ≤ u) :
    H t ≤ q t := by
  have hbalance := recovered_prefix_balance hq0 hqstep hH t ht
  omega

/-- The terminal height is zero, so the inverse coefficients sum to `k`. -/
theorem recovered_sum_eq {u k : Nat} {q c H : Nat → Nat}
    (hq0 : q 0 = 0) (hqu : q u = k)
    (hqstep : ∀ t, t < u → q (t + 1) = q t + c t)
    (hH : HeightLegal u c H) :
    coefficientPrefix (coefficientOfHeight c H) u = k := by
  have hbalance := recovered_prefix_balance hq0 hqstep hH u (Nat.le_refl u)
  have hend := hH.2.1
  omega

/-- A legal height profile gives a legal coefficient profile. -/
theorem backward_legal {u k : Nat} {q c H : Nat → Nat}
    (hq0 : q 0 = 0) (hqu : q u = k)
    (hqstep : ∀ t, t < u → q (t + 1) = q t + c t)
    (hH : HeightLegal u c H) :
    CoefficientsLegal u k q (coefficientOfHeight c H) := by
  refine ⟨recovered_sum_eq hq0 hqu hqstep hH, ?_⟩
  intro t ht
  have hbalance := recovered_prefix_balance hq0 hqstep hH t ht
  omega

/-- Second inverse: taking heights after the recovered coefficient prefix. -/
theorem backward_then_forward {u : Nat} {q c H : Nat → Nat}
    (hq0 : q 0 = 0)
    (hqstep : ∀ t, t < u → q (t + 1) = q t + c t)
    (hH : HeightLegal u c H) (t : Nat) (ht : t ≤ u) :
    heightOfCoefficients q (coefficientOfHeight c H) t = H t := by
  have hbalance := recovered_prefix_balance hq0 hqstep hH t ht
  unfold heightOfCoefficients
  omega

/-- Factoring positive exponents into `1 + a*b` factors their prefixes too. -/
theorem scaled_prefix (a : Nat) (b : Nat → Nat) (t : Nat) :
    coefficientPrefix (fun i => 1 + a * b i) t =
      t + a * coefficientPrefix b t := by
  induction t with
  | zero => simp
  | succ t ih =>
      simp only [coefficientPrefix_succ, ih, Nat.mul_add]
      omega

theorem scaled_total {u k : Nat} (a : Nat) (b : Nat → Nat)
    (htotal : coefficientPrefix b u = k) :
    coefficientPrefix (fun i => 1 + a * b i) u = u + a * k := by
  rw [scaled_prefix, htotal]

/-- With positive scale, total exponent weight and coefficient weight agree. -/
theorem scaled_total_iff (u k a : Nat) (ha : 0 < a) (b : Nat → Nat) :
    coefficientPrefix (fun i => 1 + a * b i) u = u + a * k ↔
      coefficientPrefix b u = k := by
  rw [scaled_prefix]
  constructor
  · intro h
    exact Nat.mul_left_cancel ha (by omega)
  · intro h
    rw [h]

/-- Decoding a scaled positive exponent recovers its coefficient. -/
theorem coefficient_of_scaled_exponent (a b : Nat) (ha : 0 < a) :
    ((1 + a * b) - 1) / a = b := by
  have hgap : (1 + a * b) - 1 = a * b := by omega
  rw [hgap]
  exact Nat.mul_div_cancel_left b ha

/-- Any positive exponent with an `a`-divisible gap has the required form. -/
theorem exponent_of_divisible_gap (a e : Nat) (ha : 0 < a)
    (he : 1 ≤ e) (hdiv : a ∣ e - 1) :
    1 + a * ((e - 1) / a) = e := by
  obtain ⟨b, hb⟩ := hdiv
  rw [hb, Nat.mul_div_cancel_left b ha]
  omega

/--
The crucial residue argument in R1.  Once `r < a`, the ordinary canonical
prefix inequality is equivalent to the quotient prefix inequality.
-/
theorem ordinary_legal_iff (a t q B r : Nat) (hr : r < a) :
    t + a * B ≤ t + a * q + r ↔ B ≤ q := by
  constructor
  · intro hlegal
    by_contra hnot
    have hsucc : q + 1 ≤ B := by omega
    have hmul := Nat.mul_le_mul_left a hsucc
    simp only [Nat.mul_add, Nat.mul_one] at hmul
    omega
  · intro hbound
    have hmul := Nat.mul_le_mul_left a hbound
    omega

/-- The exact ordinary-height decomposition, with no truncated subtraction. -/
theorem ordinary_height_exact (a t q B H r : Nat) (hbalance : B + H = q) :
    (t + a * q + r) - (t + a * B) = r + a * H := by
  have hmul : a * B + a * H = a * q := by
    simpa only [Nat.mul_add] using congrArg (fun x : Nat => a * x) hbalance
  omega

/-- Ordinary finite gcd, with the standard empty-list value zero. -/
def coefficientGcd : List Nat → Nat
  | [] => 0
  | b :: bs => Nat.gcd b (coefficientGcd bs)

/-- Gcd scaling on a finite coefficient list. -/
theorem coefficientGcd_map_scale (a : Nat) (bs : List Nat) :
    coefficientGcd (bs.map (fun b => a * b)) = a * coefficientGcd bs := by
  induction bs with
  | nil => simp [coefficientGcd]
  | cons b bs ih =>
      simp only [List.map_cons, coefficientGcd, ih]
      rw [Nat.mul_comm a b, Nat.mul_comm a (coefficientGcd bs)]
      rw [Nat.gcd_mul_right]
      exact Nat.mul_comm _ _

/-- The gcd of actual gaps is the divisor `a` times the coefficient gcd. -/
theorem gcd_scaled_gaps (a : Nat) (bs : List Nat) :
    coefficientGcd (bs.map (fun b => (1 + a * b) - 1)) =
      a * coefficientGcd bs := by
  have hgap : (fun b : Nat => (1 + a * b) - 1) = (fun b : Nat => a * b) := by
    funext b
    omega
  rw [hgap]
  exact coefficientGcd_map_scale a bs

/-- Positive scaling has exact gcd `a` precisely on coefficient gcd one. -/
theorem gcd_scaled_gaps_eq_iff (a : Nat) (ha : 0 < a) (bs : List Nat) :
    coefficientGcd (bs.map (fun b => (1 + a * b) - 1)) = a ↔
      coefficientGcd bs = 1 := by
  rw [gcd_scaled_gaps]
  constructor
  · intro h
    exact Nat.mul_left_cancel ha (by simpa using h)
  · intro hg
    simp [hg]

/-
Candidate floor adapters for the R1 arithmetic kernel.
Source: IAQH common context C2 and R1.
This fragment is appended inside namespace CollatzCandidates.ProfileKernel.
It has not been elaborated in the prepared Lean environment.
-/

/-- The source quotient-mechanical prefix. -/
def floorQ (u k t : Nat) : Nat := t * k / u

/-- Euclidean form of the source residue, without natural subtraction. -/
def floorR (u a k t : Nat) : Nat := a * (t * k % u) / u

/-- Ordinary mechanical prefix for n = u + a*k. -/
def floorM (u a k t : Nat) : Nat := t * (u + a * k) / u

/-- The source quotient-mechanical increment. -/
def floorC (u k t : Nat) : Nat := floorQ u k (t + 1) - floorQ u k t

theorem floorQ_zero (u k : Nat) : floorQ u k 0 = 0 := by
  simp [floorQ]

theorem floorQ_terminal {u : Nat} (hu : 0 < u) (k : Nat) :
    floorQ u k u = k := by
  exact Nat.mul_div_cancel_left k hu

theorem floor_scaled_decomposition {u : Nat} (hu : 0 < u) (a k t : Nat) :
    t * (a * k) / u = a * floorQ u k t + floorR u a k t := by
  have hnum : t * (a * k) =
      a * (t * k % u) + u * (a * (t * k / u)) := by
    calc
      t * (a * k) = a * (t * k) := by ring
      _ = a * (u * (t * k / u) + t * k % u) :=
        (congrArg (fun v : Nat => a * v) (Nat.div_add_mod (t * k) u)).symm
      _ = a * (t * k % u) + u * (a * (t * k / u)) := by ring
  unfold floorQ floorR
  rw [hnum, Nat.add_mul_div_left _ _ hu]
  omega

theorem floor_mechanical_decomposition {u : Nat} (hu : 0 < u)
    (a k t : Nat) :
    floorM u a k t = t + a * floorQ u k t + floorR u a k t := by
  have hnum : t * (u + a * k) = t * (a * k) + u * t := by ring
  unfold floorM
  rw [hnum, Nat.add_mul_div_left _ _ hu,
    floor_scaled_decomposition hu a k t]
  omega

theorem floor_residue_source {u : Nat} (hu : 0 < u) (a k t : Nat) :
    floorR u a k t = t * (a * k) / u - a * floorQ u k t := by
  have h := floor_scaled_decomposition hu a k t
  omega

theorem floor_residue_lt {u a : Nat} (hu : 0 < u) (ha : 0 < a)
    (k t : Nat) : floorR u a k t < a := by
  apply (Nat.div_lt_iff_lt_mul hu).2
  exact Nat.mul_lt_mul_of_pos_left (Nat.mod_lt (t * k) hu) ha

theorem floorQ_step_mono {u : Nat} (hu : 0 < u) (k t : Nat) :
    floorQ u k t <= floorQ u k (t + 1) := by
  unfold floorQ
  apply (Nat.le_div_iff_mul_le hu).2
  exact (Nat.div_mul_le_self (t * k) u).trans
    (Nat.mul_le_mul_right k (Nat.le_succ t))

theorem floorC_balance {u : Nat} (hu : 0 < u) (k t : Nat) :
    floorQ u k (t + 1) = floorQ u k t + floorC u k t := by
  have h := floorQ_step_mono hu k t
  unfold floorC
  omega

theorem floorC_le_one {u k : Nat} (hu : 0 < u) (hk : k < u)
    (t : Nat) : floorC u k t <= 1 := by
  have hr := Nat.mod_lt (t * k) hu
  have hdecomp : floorQ u k t * u + t * k % u = t * k := by
    simpa [floorQ, Nat.mul_comm] using (Nat.div_add_mod (t * k) u)
  have hnum : (t + 1) * k = floorQ u k t * u + (t * k % u + k) := by
    calc
      (t + 1) * k = t * k + k := by ring
      _ = (floorQ u k t * u + t * k % u) + k := by rw [hdecomp]
      _ = floorQ u k t * u + (t * k % u + k) := by omega
  have hbound : (t + 1) * k < (floorQ u k t + 2) * u := by
    calc
      (t + 1) * k = floorQ u k t * u + (t * k % u + k) := hnum
      _ < floorQ u k t * u + (u + u) :=
        Nat.add_lt_add_left (by omega) _
      _ = (floorQ u k t + 2) * u := by ring
  have hq : floorQ u k (t + 1) < floorQ u k t + 2 :=
    (Nat.div_lt_iff_lt_mul hu).2 hbound
  unfold floorC
  omega

theorem floorC_zero_or_one {u k : Nat} (hu : 0 < u) (hk : k < u)
    (t : Nat) : floorC u k t = 0 \/ floorC u k t = 1 := by
  have h := floorC_le_one hu hk t
  omega

/-
Uncompiled consumer adapter for the actual LWORD1 chronological list interface.

Append this fragment inside `CollatzCandidates.ProfileKernel`, after the
coordinate kernel, and import `CollatzCandidates.Words` at the module top.

The shared source defines
  Words.prefixExponent w t := Words.totalExponent (w.take t).
No new word carrier or numerator is introduced here.
-/

/-- Prefix sums depend only on the coefficient values below the boundary. -/
theorem coefficientPrefix_congr {b d : Nat → Nat} (t : Nat)
    (h : ∀ i, i < t → b i = d i) :
    coefficientPrefix b t = coefficientPrefix d t := by
  revert h
  induction t with
  | zero =>
      intro h
      rfl
  | succ t ih =>
      intro h
      have hprefix : ∀ i, i < t → b i = d i := by
        intro i hi
        exact h i (by omega)
      have hlast : b t = d t := h t (by omega)
      change coefficientPrefix b t + b t = coefficientPrefix d t + d t
      rw [ih hprefix, hlast]

/-- Moving the first term out of a prefix leaves the shifted coefficient sum. -/
theorem coefficientPrefix_shift (b : Nat → Nat) (t : Nat) :
    coefficientPrefix b (t + 1) =
      b 0 + coefficientPrefix (fun i => b (i + 1)) t := by
  induction t with
  | zero =>
      simp
  | succ t ih =>
      change coefficientPrefix b (t + 1) + b (t + 1) =
        b 0 + (coefficientPrefix (fun i => b (i + 1)) t + b (t + 1))
      rw [ih, Nat.add_assoc]

/--
The arithmetic kernel's prefix is exactly the shared chronological word
prefix.  This holds for all boundaries, including boundaries beyond the list
length, because out-of-range coefficient values are zero.
-/
theorem coefficientPrefix_list (bs : List Nat) (t : Nat) :
    coefficientPrefix (fun i => bs.getD i 0) t = Words.prefixExponent bs t := by
  induction bs generalizing t with
  | nil =>
      induction t with
      | zero =>
          simp
      | succ t ih =>
          simpa [coefficientPrefix_succ, Words.prefixExponent,
            Words.totalExponent] using ih
  | cons x bs ih =>
      cases t with
      | zero =>
          simp
      | succ t =>
          rw [coefficientPrefix_shift]
          have htail :
              (fun i : Nat => (x :: bs).getD (i + 1) 0) =
                (fun i : Nat => bs.getD i 0) := by
            funext i
            exact List.getD_cons_succ
          rw [List.getD_cons_zero, htail, ih t]
          simp only [Words.prefixExponent, List.take_succ_cons,
            Words.totalExponent_cons]

/-- The arithmetic full coefficient sum is the shared total exponent. -/
theorem coefficientPrefix_list_length (bs : List Nat) :
    coefficientPrefix (fun i => bs.getD i 0) bs.length = Words.totalExponent bs := by
  rw [coefficientPrefix_list, Words.prefixExponent_length]

/-- The shared word prefix satisfies the arithmetic kernel's step recurrence. -/
theorem prefixExponent_succ_getD (bs : List Nat) (t : Nat) :
    Words.prefixExponent bs (t + 1) =
      Words.prefixExponent bs t + bs.getD t 0 := by
  rw [← coefficientPrefix_list bs (t + 1), coefficientPrefix_succ,
    coefficientPrefix_list bs t]

/-- Enumerate exactly the first `u` values in chronological order, using the
already shared finite word type. -/
def prefixWord (e : Nat → Nat) (u : Nat) : Words.ExponentWord :=
  (List.range u).map e

@[simp] theorem prefixWord_zero (e : Nat → Nat) : prefixWord e 0 = [] := by
  simp [prefixWord]

@[simp] theorem prefixWord_length (e : Nat → Nat) (u : Nat) :
    (prefixWord e u).length = u := by
  simp [prefixWord]

/-- Appending the next exponent matches the coefficient prefix recurrence. -/
theorem prefixWord_succ (e : Nat → Nat) (u : Nat) :
    prefixWord e (u + 1) = prefixWord e u ++ [e u] := by
  simp [prefixWord, List.range_succ]

/-- The shared total exponent equals the kernel's ordinary finite prefix sum. -/
theorem totalExponent_prefixWord (e : Nat → Nat) (u : Nat) :
    Words.totalExponent (prefixWord e u) = coefficientPrefix e u := by
  induction u with
  | zero => simp
  | succ u ih =>
      rw [prefixWord_succ, Words.totalExponent_append, ih]
      simp only [Words.totalExponent_cons, Words.totalExponent_nil,
        Nat.add_zero, coefficientPrefix_succ]

/-- Taking any licensed prefix returns the factory at that shorter length. -/
theorem prefixWord_take (e : Nat → Nat) (u t : Nat) (ht : t ≤ u) :
    (prefixWord e u).take t = prefixWord e t := by
  unfold prefixWord
  rw [← List.map_take, List.take_range, Nat.min_eq_left ht]

/-- The actual shared prefix exponent agrees with the kernel sum at every
boundary, including `t = 0` and `t = u`. -/
theorem prefixExponent_prefixWord (e : Nat → Nat) (u t : Nat) (ht : t ≤ u) :
    Words.prefixExponent (prefixWord e u) t = coefficientPrefix e t := by
  rw [Words.prefixExponent, prefixWord_take e u t ht, totalExponent_prefixWord]

/-- The factory has exactly the requested exponent at every word position. -/
theorem prefixWord_getElem? (e : Nat → Nat) (u t : Nat) (ht : t < u) :
    (prefixWord e u)[t]? = some (e t) := by
  change ((List.range u).map e)[t]? = some (e t)
  rw [List.getElem?_map, List.getElem?_range ht]
  rfl

/-- The default is irrelevant on the licensed finite index range. -/
theorem prefixWord_getD (e : Nat → Nat) (u t fallback : Nat) (ht : t < u) :
    (prefixWord e u).getD t fallback = e t := by
  rw [List.getD_eq_getElem?_getD, prefixWord_getElem? e u t ht]
  rfl

/-- Pointwise agreement on the finite source domain gives equality of words.
Values at and beyond `u` impose no assumptions on this inverse packaging. -/
theorem prefixWord_congr (e f : Nat → Nat) (u : Nat)
    (hef : ∀ t, t < u → e t = f t) :
    prefixWord e u = prefixWord f u := by
  unfold prefixWord
  apply List.map_congr_left
  intro t ht
  exact hef t (List.mem_range.mp ht)

/-- Mapping coefficients to exponents commutes with their finite enumeration.
This directly connects reconstructed words to the kernel's finite gcd lemmas. -/
theorem prefixWord_map (f e : Nat → Nat) (u : Nat) :
    prefixWord (fun t => f (e t)) u = (prefixWord e u).map f := by
  exact (List.map_map (g := f) (f := e) (l := List.range u)).symm

/-- Every existing shared word is recovered from its finite indexed values.
Thus the inverse can be stated as equality of actual shared Lists. -/
theorem prefixWord_recover (w : Words.ExponentWord) (fallback : Nat) :
    prefixWord (fun t => w.getD t fallback) w.length = w := by
  apply List.ext_getElem (prefixWord_length _ _)
  intro t htFactory htWord
  rw [List.getElem_eq_getD fallback, List.getElem_eq_getD fallback]
  exact prefixWord_getD (fun i => w.getD i fallback) w.length t fallback htWord

/-- Forward adapter for an existing word's finite coefficient-function view. -/
theorem coefficientPrefix_getD (w : Words.ExponentWord) (fallback t : Nat)
    (ht : t ≤ w.length) :
    coefficientPrefix (fun i => w.getD i fallback) t =
      Words.prefixExponent w t := by
  have h := prefixExponent_prefixWord
    (fun i => w.getD i fallback) w.length t ht
  rw [prefixWord_recover w fallback] at h
  exact h.symm

/-- Full-length specialization for an existing shared word. -/
theorem coefficientPrefix_getD_length (w : Words.ExponentWord) (fallback : Nat) :
    coefficientPrefix (fun i => w.getD i fallback) w.length =
      Words.totalExponent w := by
  have h := totalExponent_prefixWord (fun i => w.getD i fallback) w.length
  rw [prefixWord_recover w fallback] at h
  exact h.symm

/- Actual LWORD1-list to quotient-height adapter; uncompiled candidate fragment.
   Append in CollatzCandidates.ProfileKernel after the floor and list bridges. -/

/-- Decode the divisor-a coefficient of a letter of the shared word. -/
def coefficientAt (a : Nat) (w : Words.ExponentWord) (i : Nat) : Nat :=
  (w.getD i 0 - 1) / a

/-- The ordinary legal word domain from IAQH-R1. These are word/cut hypotheses,
not integer-cycle, endpoint, exact-gcd, or least-period conclusions. -/
def DivisorWordLegal (u a k : Nat) (w : Words.ExponentWord) : Prop :=
  w.length = u ∧ Words.totalExponent w = u + a * k ∧
    (∀ i, i < u → 1 ≤ w.getD i 0 ∧ a ∣ w.getD i 0 - 1) ∧
    ∀ t, t ≤ u → Words.prefixExponent w t ≤ floorM u a k t

/-- Quotient height is computed from this same chronological word. -/
def wordHeight (u a k : Nat) (w : Words.ExponentWord) (t : Nat) : Nat :=
  heightOfCoefficients (floorQ u k) (coefficientAt a w) t

theorem word_prefix_scaled {u a k : Nat} {w : Words.ExponentWord}
    (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (t : Nat) (ht : t ≤ u) :
    Words.prefixExponent w t = t + a * coefficientPrefix (coefficientAt a w) t := by
  rw [← coefficientPrefix_list]
  calc
    coefficientPrefix (fun i => w.getD i 0) t =
        coefficientPrefix (fun i => 1 + a * coefficientAt a w i) t := by
      apply coefficientPrefix_congr
      intro i hi
      have hletter := hw.2.2.1 i (by omega)
      exact (exponent_of_divisible_gap a (w.getD i 0) ha
        hletter.1 hletter.2).symm
    _ = t + a * coefficientPrefix (coefficientAt a w) t :=
      scaled_prefix a (coefficientAt a w) t

theorem word_coefficients_legal {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w) :
    CoefficientsLegal u k (floorQ u k) (coefficientAt a w) := by
  have htotal := word_prefix_scaled ha hw u (Nat.le_refl u)
  have hlast : Words.prefixExponent w u = Words.totalExponent w := by
    rw [← hw.1]
    exact Words.prefixExponent_length w
  have hweight := hw.2.1
  refine ⟨?_, ?_⟩
  · apply Nat.mul_left_cancel ha
    omega
  · intro t ht
    have hcut := hw.2.2.2 t ht
    rw [word_prefix_scaled ha hw t ht,
      floor_mechanical_decomposition hu a k t] at hcut
    exact (ordinary_legal_iff a t (floorQ u k t)
      (coefficientPrefix (coefficientAt a w) t) (floorR u a k t)
      (floor_residue_lt hu ha k t)).mp hcut

theorem wordHeight_legal {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w) :
    HeightLegal u (floorC u k) (wordHeight u a k w) := by
  exact forward_legal (floorQ_zero u k) (floorQ_terminal hu k)
    (fun t _ => floorC_balance hu k t) (word_coefficients_legal hu ha hw)

theorem wordHeight_bound {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (t : Nat) (ht : t ≤ u) : wordHeight u a k w t ≤ floorQ u k t := by
  have hbalance := forward_balance (word_coefficients_legal hu ha hw) t ht
  change heightOfCoefficients (floorQ u k) (coefficientAt a w) t ≤ floorQ u k t
  omega

/-- This is the exact exponent used by the shared numerator in the mass proof. -/
theorem wordHeight_prefix {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (t : Nat) (ht : t ≤ u) :
    Words.prefixExponent w t = t + a * (floorQ u k t - wordHeight u a k w t) := by
  have hbalance := forward_balance (word_coefficients_legal hu ha hw) t ht
  have hB : coefficientPrefix (coefficientAt a w) t =
      floorQ u k t - wordHeight u a k w t := by
    unfold wordHeight
    omega
  rw [word_prefix_scaled ha hw t ht, hB]

/-- Source ordinary-height formula at the same index and cut. -/
theorem wordHeight_ordinary {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (t : Nat) (ht : t ≤ u) :
    floorM u a k t - Words.prefixExponent w t =
      floorR u a k t + a * wordHeight u a k w t := by
  have hbalance := forward_balance (word_coefficients_legal hu ha hw) t ht
  have hb : coefficientPrefix (coefficientAt a w) t + wordHeight u a k w t =
      floorQ u k t := by
    unfold wordHeight
    omega
  rw [floor_mechanical_decomposition hu a k t, word_prefix_scaled ha hw t ht]
  exact ordinary_height_exact a t (floorQ u k t)
    (coefficientPrefix (coefficientAt a w) t) (wordHeight u a k w t)
    (floorR u a k t) hb

theorem wordHeight_decodes_coefficients {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (i : Nat) (hi : i < u) :
    coefficientOfHeight (floorC u k) (wordHeight u a k w) i = coefficientAt a w i := by
  exact forward_then_backward (fun t _ => floorC_balance hu k t)
    (word_coefficients_legal hu ha hw) i hi

/-- The forward map followed by height decoding recovers the original letter. -/
theorem wordHeight_recovers_letter {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w)
    (i : Nat) (hi : i < u) :
    1 + a * coefficientOfHeight (floorC u k) (wordHeight u a k w) i =
      w.getD i 0 := by
  rw [wordHeight_decodes_coefficients hu ha hw i hi]
  have hletter := hw.2.2.1 i hi
  exact exponent_of_divisible_gap a (w.getD i 0) ha hletter.1 hletter.2

/-- The source positive strip implies the quotient slope is below one. -/
theorem quotientCount_lt_period {u a k : Nat} (ha : 0 < a) (hstrip : a * k < u) :
    k < u := by
  have hle : 1 * k ≤ a * k := Nat.mul_le_mul_right k ha
  have hk : k ≤ a * k := by simpa using hle
  exact hk.trans_lt hstrip

/- Actual quotient-height to shared-word adapter; uncompiled candidate fragment.
   Insert in ProfileKernel after the finite factory and forward word adapter. -/

/-- The inverse map constructs the single shared chronological word. -/
def wordFromHeight (u a k : Nat) (H : Nat → Nat) : Words.ExponentWord :=
  prefixWord (fun i => 1 + a * coefficientOfHeight (floorC u k) H i) u

@[simp] theorem wordFromHeight_length (u a k : Nat) (H : Nat → Nat) :
    (wordFromHeight u a k H).length = u := by
  exact prefixWord_length _ _

theorem wordFromHeight_getD (u a k : Nat) (H : Nat → Nat)
    (i fallback : Nat) (hi : i < u) :
    (wordFromHeight u a k H).getD i fallback =
      1 + a * coefficientOfHeight (floorC u k) H i := by
  exact prefixWord_getD _ u i fallback hi

/-- The source exponent formula holds for every boundary of the actual word. -/
theorem wordFromHeight_prefix {u a k : Nat} {H : Nat → Nat}
    (hu : 0 < u) (hH : HeightLegal u (floorC u k) H)
    (t : Nat) (ht : t ≤ u) :
    Words.prefixExponent (wordFromHeight u a k H) t =
      t + a * (floorQ u k t - H t) := by
  have hbalance := recovered_prefix_balance (floorQ_zero u k)
    (fun j _ => floorC_balance hu k j) hH t ht
  have hprefix : coefficientPrefix (coefficientOfHeight (floorC u k) H) t =
      floorQ u k t - H t := by omega
  unfold wordFromHeight
  rw [prefixExponent_prefixWord _ u t ht, scaled_prefix, hprefix]

/-- Height legality alone reconstructs a legal divisor-a word. Integrality,
exact gcd and least period are not constructor hypotheses or conclusions. -/
theorem wordFromHeight_legal {u a k : Nat} {H : Nat → Nat}
    (hu : 0 < u) (ha : 0 < a) (hH : HeightLegal u (floorC u k) H) :
    DivisorWordLegal u a k (wordFromHeight u a k H) := by
  have hsum := recovered_sum_eq (floorQ_zero u k) (floorQ_terminal hu k)
    (fun j _ => floorC_balance hu k j) hH
  refine ⟨wordFromHeight_length u a k H, ?_, ?_, ?_⟩
  · unfold wordFromHeight
    rw [totalExponent_prefixWord, scaled_prefix, hsum]
  · intro i hi
    rw [wordFromHeight_getD u a k H i 0 hi]
    refine ⟨by omega, ?_⟩
    refine ⟨coefficientOfHeight (floorC u k) H i, ?_⟩
    omega
  · intro t ht
    rw [wordFromHeight_prefix hu hH t ht,
      floor_mechanical_decomposition hu a k t]
    have hmul := Nat.mul_le_mul_left a (Nat.sub_le (floorQ u k t) (H t))
    omega

theorem wordFromHeight_coefficient {u a k : Nat} {H : Nat → Nat}
    (ha : 0 < a) (i : Nat) (hi : i < u) :
    coefficientAt a (wordFromHeight u a k H) i =
      coefficientOfHeight (floorC u k) H i := by
  unfold coefficientAt
  rw [wordFromHeight_getD u a k H i 0 hi]
  exact coefficient_of_scaled_exponent a _ ha

/-- Inverse on all finite height coordinates, including both zero endpoints.
Values of an arbitrary Nat-valued H after u are outside the profile domain. -/
theorem wordHeight_wordFromHeight {u a k : Nat} {H : Nat → Nat}
    (hu : 0 < u) (ha : 0 < a) (hH : HeightLegal u (floorC u k) H)
    (t : Nat) (ht : t ≤ u) :
    wordHeight u a k (wordFromHeight u a k H) t = H t := by
  have hprefix :
      coefficientPrefix (coefficientAt a (wordFromHeight u a k H)) t =
        coefficientPrefix (coefficientOfHeight (floorC u k) H) t := by
    apply coefficientPrefix_congr
    intro i hi
    exact wordFromHeight_coefficient ha i (by omega)
  unfold wordHeight heightOfCoefficients
  rw [hprefix]
  exact backward_then_forward (floorQ_zero u k)
    (fun j _ => floorC_balance hu k j) hH t ht

/-- The other inverse is literal equality of the original shared list. -/
theorem wordFromHeight_wordHeight {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w) :
    wordFromHeight u a k (wordHeight u a k w) = w := by
  unfold wordFromHeight
  calc
    prefixWord (fun i => 1 + a *
        coefficientOfHeight (floorC u k) (wordHeight u a k w) i) u =
        prefixWord (fun i => w.getD i 0) u := by
      apply prefixWord_congr
      intro i hi
      exact wordHeight_recovers_letter hu ha hw i hi
    _ = w := by
      rw [← hw.1]
      exact prefixWord_recover w 0

/-- This finite-coordinate equality is exactly the injectivity needed in R1.
It deliberately makes no equality claim for the unused infinite tails. -/
theorem wordHeight_injective {u a k : Nat} {w v : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a)
    (hw : DivisorWordLegal u a k w) (hv : DivisorWordLegal u a k v)
    (h : ∀ t, t ≤ u → wordHeight u a k w t = wordHeight u a k v t) :
    w = v := by
  calc
    w = wordFromHeight u a k (wordHeight u a k w) :=
      (wordFromHeight_wordHeight hu ha hw).symm
    _ = wordFromHeight u a k (wordHeight u a k v) := by
      unfold wordFromHeight
      apply prefixWord_congr
      intro i hi
      unfold coefficientOfHeight
      rw [h i (by omega), h (i + 1) (by omega)]
    _ = v := wordFromHeight_wordHeight hu ha hv

/-- The quotient-mechanical baseline is the zero-height profile. -/
theorem zeroHeight_legal (u k : Nat) :
    HeightLegal u (floorC u k) (fun _ => 0) := by
  refine ⟨rfl, rfl, ?_⟩
  intro t ht
  exact Nat.zero_le _

/-- Finite coefficients belonging to this actual reconstructed word. -/
def coefficientWord (u k : Nat) (H : Nat → Nat) : List Nat :=
  prefixWord (coefficientOfHeight (floorC u k) H) u

theorem wordFromHeight_eq_map (u a k : Nat) (H : Nat → Nat) :
    wordFromHeight u a k H =
      (coefficientWord u k H).map (fun b => 1 + a * b) := by
  exact prefixWord_map (fun b => 1 + a * b)
    (coefficientOfHeight (floorC u k) H) u

/-- Exact gap gcd is a separate qualifier on the reconstructed coefficients. -/
theorem wordFromHeight_gapGcd (u a k : Nat) (H : Nat → Nat) :
    coefficientGcd ((wordFromHeight u a k H).map (fun e => e - 1)) =
      a * coefficientGcd (coefficientWord u k H) := by
  rw [wordFromHeight_eq_map, List.map_map]
  exact gcd_scaled_gaps a (coefficientWord u k H)

theorem wordFromHeight_exactGapGcd_iff (u a k : Nat) (H : Nat → Nat)
    (ha : 0 < a) :
    coefficientGcd ((wordFromHeight u a k H).map (fun e => e - 1)) = a ↔
      coefficientGcd (coefficientWord u k H) = 1 := by
  rw [wordFromHeight_eq_map, List.map_map]
  exact gcd_scaled_gaps_eq_iff a ha (coefficientWord u k H)

/-- The same qualifier transported to the original legal word. No primitive
period conclusion follows from either side of this equivalence. -/
theorem wordHeight_exactGapGcd_iff {u a k : Nat} {w : Words.ExponentWord}
    (hu : 0 < u) (ha : 0 < a) (hw : DivisorWordLegal u a k w) :
    coefficientGcd (w.map (fun e => e - 1)) = a ↔
      coefficientGcd (coefficientWord u k (wordHeight u a k w)) = 1 := by
  have h := wordFromHeight_exactGapGcd_iff u a k (wordHeight u a k w) ha
  rw [wordFromHeight_wordHeight hu ha hw] at h
  exact h

/-- The finite gcd divides every member of the actual finite list. -/
theorem coefficientGcd_dvd_mem (bs : List Nat) :
    ∀ b, b ∈ bs → coefficientGcd bs ∣ b := by
  induction bs with
  | nil =>
      intro b hb
      cases hb
  | cons x xs ih =>
      intro b hb
      rcases List.mem_cons.mp hb with hhead | htail
      · subst b
        exact Nat.gcd_dvd_left x (coefficientGcd xs)
      · exact Nat.dvd_trans (Nat.gcd_dvd_right x (coefficientGcd xs))
          (ih b htail)

/-- The finite gcd divides the shared total of the same list. -/
theorem coefficientGcd_dvd_total (bs : List Nat) :
    coefficientGcd bs ∣ Words.totalExponent bs := by
  induction bs with
  | nil =>
      exact Nat.dvd_zero 0
  | cons x xs ih =>
      exact Nat.dvd_add (Nat.gcd_dvd_left x (coefficientGcd xs))
        (Nat.dvd_trans (Nat.gcd_dvd_right x (coefficientGcd xs)) ih)

/-- The source divisor is exactly the gcd of this word's actual finite gaps. -/
def wordGapGcd (w : Words.ExponentWord) : Nat :=
  coefficientGcd (w.map (fun e => e - 1))

/-- The source quotient count is the actual excess divided by its gap gcd. -/
def wordQuotientCount (w : Words.ExponentWord) : Nat :=
  (Words.totalExponent w - w.length) / wordGapGcd w

/-- The derived divisor divides every gap at a valid chronological position. -/
theorem wordGapGcd_dvd_gap (w : Words.ExponentWord) (i : Nat)
    (hi : i < w.length) : wordGapGcd w ∣ w.getD i 0 - 1 := by
  have hmem : w.getD i 0 ∈ w :=
    List.mem_iff_getElem.mpr ⟨i, hi, List.getElem_eq_getD 0⟩
  unfold wordGapGcd
  exact coefficientGcd_dvd_mem (w.map (fun e => e - 1)) (w.getD i 0 - 1)
    (List.mem_map_of_mem (f := fun e : Nat => e - 1) hmem)

/-- Positive exponents split into one per letter plus their actual gaps. -/
theorem positive_word_total_eq_length_add_gaps (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0) :
    Words.totalExponent w =
      w.length + Words.totalExponent (w.map (fun e => e - 1)) := by
  revert hpos
  induction w with
  | nil =>
      intro hpos
      rfl
  | cons e es ih =>
      intro hpos
      have he : 1 ≤ e := by
        simpa only [List.getD_cons_zero] using hpos 0 (by simp)
      have htail : ∀ i, i < es.length → 1 ≤ es.getD i 0 := by
        intro i hi
        have hi' : i + 1 < (e :: es).length := by
          simp only [List.length_cons]
          omega
        simpa only [List.getD_cons_succ] using hpos (i + 1) hi'
      have hsum := ih htail
      simp only [Words.totalExponent_cons, List.length_cons, List.map_cons]
      omega

/-- The actual finite gap total equals `n - u`, with subtraction justified. -/
theorem positive_word_gap_total (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0) :
    Words.totalExponent (w.map (fun e => e - 1)) =
      Words.totalExponent w - w.length := by
  have hsum := positive_word_total_eq_length_add_gaps w hpos
  omega

/-- The exact derived gcd divides the actual excess exponent count. -/
theorem wordGapGcd_dvd_excess (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0) :
    wordGapGcd w ∣ Words.totalExponent w - w.length := by
  unfold wordGapGcd
  rw [← positive_word_gap_total w hpos]
  exact coefficientGcd_dvd_total (w.map (fun e => e - 1))

/-- A strictly positive gap total forces its finite gcd to be positive. -/
theorem wordGapGcd_pos (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w) : 0 < wordGapGcd w := by
  exact Nat.pos_of_dvd_of_pos (wordGapGcd_dvd_excess w hpos) (by omega)

/-- Divisibility makes the division in the derived quotient count exact. -/
theorem wordGapGcd_mul_quotientCount (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0) :
    wordGapGcd w * wordQuotientCount w =
      Words.totalExponent w - w.length := by
  unfold wordQuotientCount
  exact Nat.mul_div_cancel' (wordGapGcd_dvd_excess w hpos)

/-- The source weight identity with both parameters computed from the word. -/
theorem word_parameter_total (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0) :
    Words.totalExponent w = w.length + wordGapGcd w * wordQuotientCount w := by
  have hsum := positive_word_total_eq_length_add_gaps w hpos
  have hfactor := wordGapGcd_mul_quotientCount w hpos
  omega

/-- The strict lower strip bound gives a positive derived quotient count. -/
theorem wordQuotientCount_pos (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w) : 0 < wordQuotientCount w := by
  have htotal := word_parameter_total w hpos
  by_contra hnot
  have hz : wordQuotientCount w = 0 := by omega
  rw [hz, Nat.mul_zero, Nat.add_zero] at htotal
  omega

/-- The strict upper strip bound gives the source inequality `a*k < u`. -/
theorem word_parameter_gap_lt_length (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hhi : Words.totalExponent w < 2 * w.length) :
    wordGapGcd w * wordQuotientCount w < w.length := by
  have htotal := word_parameter_total w hpos
  omega

/--
Noncircular prefix scaling: only positive letters and their gap divisibility
are assumed. Neither a cut, a prescribed total, nor `DivisorWordLegal` is used.
-/
theorem word_prefix_scaled_of_divisible_gaps (a : Nat) (w : Words.ExponentWord)
    (ha : 0 < a)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hdiv : ∀ i, i < w.length → a ∣ w.getD i 0 - 1)
    (t : Nat) (ht : t ≤ w.length) :
    Words.prefixExponent w t = t + a * coefficientPrefix (coefficientAt a w) t := by
  rw [← coefficientPrefix_list w t]
  calc
    coefficientPrefix (fun i => w.getD i 0) t =
        coefficientPrefix (fun i => 1 + a * coefficientAt a w i) t := by
      apply coefficientPrefix_congr
      intro i hi
      have hiw : i < w.length := by omega
      exact (exponent_of_divisible_gap a (w.getD i 0) ha
        (hpos i hiw) (hdiv i hiw)).symm
    _ = t + a * coefficientPrefix (coefficientAt a w) t :=
      scaled_prefix a (coefficientAt a w) t

/-- Full-length version of the noncircular positive-gap prefix identity. -/
theorem word_total_scaled_of_divisible_gaps (a : Nat) (w : Words.ExponentWord)
    (ha : 0 < a)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hdiv : ∀ i, i < w.length → a ∣ w.getD i 0 - 1) :
    Words.totalExponent w =
      w.length + a * coefficientPrefix (coefficientAt a w) w.length := by
  have h := word_prefix_scaled_of_divisible_gaps a w ha hpos hdiv
    w.length (Nat.le_refl w.length)
  rw [Words.prefixExponent_length] at h
  exact h

/-- The decoded coefficient sum is the quotient count computed from `n-u`. -/
theorem word_coefficient_total_eq_quotientCount (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w) :
    coefficientPrefix (coefficientAt (wordGapGcd w) w) w.length =
      wordQuotientCount w := by
  have ha := wordGapGcd_pos w hpos hlo
  have hscaled := word_total_scaled_of_divisible_gaps (wordGapGcd w) w ha hpos
    (fun i hi => wordGapGcd_dvd_gap w i hi)
  have htotal := word_parameter_total w hpos
  apply Nat.mul_left_cancel ha
  omega

/--
The supplied actual word cut gives the existing R1 legal-word predicate with
both parameters now derived from this word. No cycle interpretation is used.
-/
theorem divisorWordLegal_of_word_parameters (w : Words.ExponentWord)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hcut : ∀ t, t ≤ w.length →
      Words.prefixExponent w t ≤ t * Words.totalExponent w / w.length) :
    DivisorWordLegal w.length (wordGapGcd w) (wordQuotientCount w) w := by
  refine ⟨rfl, word_parameter_total w hpos, ?_, ?_⟩
  · intro i hi
    exact ⟨hpos i hi, wordGapGcd_dvd_gap w i hi⟩
  · intro t ht
    change Words.prefixExponent w t ≤
      t * (w.length + wordGapGcd w * wordQuotientCount w) / w.length
    rw [← word_parameter_total w hpos]
    exact hcut t ht

/--
The exact-gcd qualifier is now proved for the decoded coefficient word,
because the chosen scale is the original word's actual gap gcd.
-/
theorem word_parameter_coefficientGcd_one (w : Words.ExponentWord)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w)
    (hcut : ∀ t, t ≤ w.length →
      Words.prefixExponent w t ≤ t * Words.totalExponent w / w.length) :
    coefficientGcd
      (coefficientWord w.length (wordQuotientCount w)
        (wordHeight w.length (wordGapGcd w) (wordQuotientCount w) w)) = 1 := by
  have ha := wordGapGcd_pos w hpos hlo
  have hw := divisorWordLegal_of_word_parameters w hpos hcut
  exact (wordHeight_exactGapGcd_iff hu ha hw).mp rfl

/--
R1 parameter package for an actual finite shared word with the supplied source
strip and cut. All displayed parameters and coefficient data come from `w`.
-/
theorem word_source_parameters (w : Words.ExponentWord)
    (hu : 0 < w.length)
    (hpos : ∀ i, i < w.length → 1 ≤ w.getD i 0)
    (hlo : w.length < Words.totalExponent w)
    (hhi : Words.totalExponent w < 2 * w.length)
    (hcut : ∀ t, t ≤ w.length →
      Words.prefixExponent w t ≤ t * Words.totalExponent w / w.length) :
    0 < wordGapGcd w ∧
      0 < wordQuotientCount w ∧
      Words.totalExponent w = w.length + wordGapGcd w * wordQuotientCount w ∧
      wordGapGcd w * wordQuotientCount w < w.length ∧
      DivisorWordLegal w.length (wordGapGcd w) (wordQuotientCount w) w ∧
      coefficientGcd
        (coefficientWord w.length (wordQuotientCount w)
          (wordHeight w.length (wordGapGcd w) (wordQuotientCount w) w)) = 1 := by
  exact ⟨wordGapGcd_pos w hpos hlo,
    wordQuotientCount_pos w hpos hlo,
    word_parameter_total w hpos,
    word_parameter_gap_lt_length w hpos hhi,
    divisorWordLegal_of_word_parameters w hpos hcut,
    word_parameter_coefficientGcd_one w hu hpos hlo hcut⟩

end CollatzCandidates.ProfileKernel
