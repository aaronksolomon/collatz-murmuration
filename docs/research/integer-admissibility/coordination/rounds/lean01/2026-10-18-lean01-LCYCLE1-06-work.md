# LEAN01 LCYCLE1/06 — one-root sufficiency, physical parity and exact-first-edge source

- **Date:** 2026-10-18, America/Los_Angeles.
- **Lane/identity:** continuing `lean01/LCYCLE1`, original immutable claim `dfa6212bd3343a47c3fef085a176f5ee`; predecessor [LCYCLE1/05](2026-10-17-lean01-LCYCLE1-05-work.md).
- **Remit:** owned Cycles/Rooting candidate development; LCR1 is integrator; LCHECK1 is primary uninvolved semantic reviewer. No worker dispatch is implied.
- **Direction/source:** frozen LEAN01 direction Git blob `6f22d2c273d664c50145749fea010409c8a4f0a7`; source baseline `02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf`, selected CC-R1–R7a `eb79bac106bfe8941d964d0c83a40de95b1a5655`.
- **Code baseline:** owned branch `lean01/lcycle1` remains `dc75d52774884410e0c5eb988a7063b2cbbca200`; checked source Cycles blob `73b5185488ec09270328f58f67b3a16a3e8652ee`. Previous source-only [LCYCLE1/05 Cycles](2026-10-17-lean01-LCYCLE1-05-files/CollatzCandidates/Cycles.lean) Git blob `878bb58c5adb6d054a386e6bdc8b771b6a97dd61`.
- **New file:** [LCYCLE1/06 Cycles.lean](2026-10-18-lean01-LCYCLE1-06-files/CollatzCandidates/Cycles.lean), proposed Git blob `4ccc0a87b5453a4f992ff5b99c822014e3454713`. It is a complete package-relative replacement candidate for `lean/CollatzCandidates/Cycles.lean` **after** a renewed checkpoint; it is **not** a change to the branch or accepted code.
- **Shared dependency:** unchanged Words `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`, blob `3965b27834696b40329dee8c08c3d524cc6b2844`. Lean 4.34.1, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. The only new import relative to /05 Cycles is the existing pinned `Mathlib.Algebra.Ring.Int.Parity`.
- **Execution:** LCYCLE1 already used **3/3 hosted changed-source checks** at `8c7d3f4`, `9f48e64`, `dc75d52`. The October 18 board still requires an explicit LCR1 checkpoint; the LEAN01 folder contains only LCR1/01–05. There has been **no new Lean check, axiom print output, replay, independent semantic review, accepted-root promotion or adoption** of /05 or /06. The new source merely contains 12 `#print axioms` requests, not their results.
- **Disposition:** new, mathematically justified source-only **candidate** proving the missing signed integer path construction from one numerator divisibility. No new mathematical theorem independent of CC-R5 is claimed; formal kernel proof remains outstanding.
- **Return/next discriminator:** `awaiting-resume` at the unchanged hosted-check boundary, after producing full owned source plus exact dependency/review handoff. LCR1 must record the renewed bounded iteration allowance before an owned source-changing branch push. No background work continues after return.

## 1. Gain over LCYCLE1/05

[LCYCLE1/05](2026-10-17-lean01-LCYCLE1-05-work.md) supplied an uncompiled canonical maximum-walk cut and actual physical rotation, plus the *one-edge* CC-R5 divisibility propagation `numerator_divisible_after_first` on Cycles. Merely showing divisibility at adjacent printed cuts does **not** alone construct the genuine actual state path. This /06 source adds the missing induction, which retains a single physical root and a single shared `Words.numerator`.

The strongest formalizable new statement in the source is:

```lean
theorem RawCycle.exists_of_one_root (w : ExponentWord)
    (hw : w ≠ []) (hletters : ∀ e ∈ w, 0 < e)
    (hd : determinant w ∣ (numerator w : ℤ)) :
    ∃ c : RawCycle w, determinant w * c.root = (numerator w : ℤ)
```

Here `RawCycle w` is the **unchanged** record containing only `root : ℤ` and `path : Path w root root`, where each `Path.cons` stores an actual edge `2^e y=3x+1`. The return is a constructive existence claim for the original fixed word, not a new carrier axiom or an unrelated quotient root.

### Full induction invariant and proof

For a split `w=a++b`, define `D=2^{E(w)}-3^{|w|}` and `ρ=Words.numerator`. The new `Path.of_divisible_split` proposes:

```math
D\mid\rho(a b),\quad e>0\text{ for every letter in }ab
\quad\Longrightarrow\quad
\exists x,y\in\mathbb Z:
\begin{cases}
\mathrm{Path}(a,x,y),\\
D x=\rho(a b),\\
D y=\rho(b a).
\end{cases}
\tag{LCYCLE1-06-INVARIANT}
```

Induct on the consumed prefix `a`.

- **Empty consumed prefix:** take `x=y` to be the integer witness of `D\mid\rho(b)`; `Path.nil x` witnesses the unchanged state.
- **Step `a=e::a'`:** the /05 adjacent relation says
  `2^e ρ((a'++b)++[e]) = 3ρ(e::(a'++b))+D`.
  Because `e>0`, `D=2^{E(w)}-3^{|w|}` is odd, so `D` is coprime with `2^e`. This yields divisibility at the next cyclic cut `(a'++b)++[e]`. Apply the induction hypothesis to `a'` and `b++[e]`, obtaining integers `y,z`, a genuine tail `Path a' y z`, and their exact rotated-numerator identities.
- The common determinant in both induction instances is **literally equal** because the two words permute the same positive letters. Multiplying the adjacent numerator identity by the quotient equations yields
  `D(2^e y)=D(3x+1)`. Odd `D\ne0` permits cancellation, so `2^e y=3x+1`, and `Path.cons` prepends the genuine edge to the already built tail. The endpoint `z` still satisfies `Dz=ρ(b++(e::a'))`.

At the full word `a=w,b=[]`, both constructed endpoint equations become `Dx=ρ(w)=Dy`. Since `D\ne0`, `x=y). Thus the constructed path literally closes at one integer `x`, proving the proposed `RawCycle.exists_of_one_root` conclusion. The proof does **not** infer integer states by assuming integrality at every rotation. That property emerges from the one-root divisor and adjacent relation.

The signed domain deliberately includes `w=[1]` and root `x=-1`, and `[1,2]` with roots `-5,-7`; the positive domain is not conflated with it. The repeated trivial word `[2,2]` returns root 1 and is **not** assigned least period 2. An exploratory exhaustive arithmetic spot-check over positive letters 1–5 and lengths 1–6 found 18 divisible/nonzero-det words, with no failure of the corresponding rotated quotient edge equations. This is only a finite sanity check, **not** Lean/semantic proof evidence.

### Source declarations added

| Declaration | Mathematical content and source boundary |
|---|---|
| `determinant_ne_zero_of_positive_letters` | nonempty positive-letter word has odd determinant, so cancellation is legal; empty word remains exceptional |
| `Path.of_divisible_split` | actual integer prefix path from one initial divisor, with matching original/rotated numerator quotients |
| `RawCycle.exists_of_one_root` | CC-R5 signed one-root sufficiency, producing an actual `RawCycle w` |
| `RawCycle.root_unique` | literal integer root uniqueness for the fixed nonempty positive-letter word; repeated word periods are allowed |
| `RawCycle.det_positive_of_positive_root`, `RawCycle.root_positive_iff_det_positive` | genuine physical root sign is equivalent to the sign of the signed determinant for nonempty actual cycles |
| `RawCycle.exists_positive_of_one_root` | combines divisor sufficiency and /05 actual-root positivity for `D>0` |
| `odd_source_of_positive_exponent`, `RawCycle.root_odd_of_positive_letters` | genuine positive-exponent edges force odd predecessor states; cyclic root is odd |
| `exact_power_of_odd_successor` | edge with odd successor has exactly `2^e\mid3x+1` and `2^{e+1}\nmid3x+1` |
| `Path.first_source_odd`, `RawCycle.first_edge_exact` | the *actual first* edge of any nonempty positive-letter raw cycle has an odd physical successor and exact prescribed exponent, including a one-letter cyclic word |

All 12 appended declarations have matching source-level `#print axioms` queries. Their presence is **not** evidence of any output or imported module closure.

## 2. Derived positive and exact itineraries: scope boundary

The new `RawCycle.exists_positive_of_one_root` statement starts from `D>0`, positive letters and `D\midρ`, returning `c : RawCycle w` with `0<c.root`. The original positive-root lemma derives this from `D\,c.root=ρ(w)>0`, so no independently selected root is introduced.

For each *actual phase* `s<|w|`, the previously compiler-passing `RawCycle.rotateAt s` returns `y,c'` and the genuine prefix path ending at **that same** `y=c'.root`. The proposed `determinant_rotate` from /05 preserves `D`; positivity at the rotated actual root follows from /05 `RawCycle.root_positive` when `D>0`. Membership preservation under `List.mem_rotate` transfers positive letters. Applying /06 `RawCycle.first_edge_exact` to each `c'` then yields positive odd physical successor and the exact exponent of that particular phase.

**Remaining formal composition:** the new file proves exactness of the first physical edge of `RawCycle (e::v)`, but does not yet quantify the entire `s<|w|` phase family in a single compiled theorem. That composition needs an explicit proof that `w.rotate s=e::v`, a dependent transport of `c' : RawCycle(w.rotate s)`, literal physical root equality, rotated-letter positivity and the selected exponent index. No such theorem is credited as already compiled or accepted. The downstream endpoint must use the *actual* selected `s,w.rotate s,c',y`, not an existential alternative.

The **strict nontrivial-cycle strip** `|w|<E(w)<2|w|` remains separate. From a genuine positive odd cycle with no state 1, every physical integer source `x>1` satisfies `3x < 3x+1=2^e y <4x`; multiplying over one *actual closed* path gives `3^{|w|}<2^{E(w)}<4^{|w|}`. A formal Lean bridge still needs (i) every cyclic state odd and positive, (ii) state-one persistence implying a cycle with any state 1 is the trivial fixed orbit, and (iii) a finite path product/induction inequality, with the repeated `[2,2]` guard. It may not be replaced by the false shortcut `|w|>1`.

The independent LARCH1 staged Endpoint consumer [LARCH1/04](2026-10-17-lean01-LARCH1-04-work.md), blob `70c2bf36d47cec6398022c1c703065e373cd707f`, is still conditional on that positive strip, rotated positive-letter predicate, and actual floor bound. The latter has an uncompiled LCYCLE1/05 Rooting source-only draft, not a checked theorem. Checkpoint A can be completed without importing LREUSE1 Incoming; the optional Incoming-based alternate proof in LCYCLE1/05 remains outside the foundational Cycles module.

## 3. Checks, adversarial scrutiny and interface request

**Completed in this invocation:** read current October 18 shared AGENTS contract, LEAN01 board, LARCH1/04 and LCHECK1/LREUSE1 review deltas; verified unchanged own/peer branch heads and frozen Words pin; inspected the actual /05 and Words source and the named Lean/Mathlib parity/coprimality APIs at the pinned Mathlib revision; supplied a complete new candidate with no `sorry`, `admit` or introduced `axiom`; exercised the finite signed quotient identity on a bounded set of small word examples; and published only owned source/work paths via the permitted Contents API. **No compiler invocation was made** under the exhausted changed-check allowance.

**Lean elaboration risks to check first once authorized:** the list-membership AC `simpa` transporting positive letters, associativity rewrites of `numerator ((a++b)++[e])` versus `numerator (a++(b++[e]))`, integer cancellation after `numerator_adjacent`, `RawCycle` indexed path constructor elimination in `first_edge_exact`, and parity lemma resolution (`Int.odd_mul`, `even_add_one`). These are exact proposed proof terms and not independently checked compiler facts. If a named tactic fails, fix only the owned source and publish the new source commit/report; do not silently postulate a stronger path/carrier.

**LCR1 checkpoint request:** record a new explicit bounded hosted execution allowance for LCYCLE1 and LARCH1 before staging this /06 candidate on `lean01/lcycle1` or triggering changed-source cloud checks. Preserve manifest's Words full pin and the exact /05 Rooting candidate source; plan changed-source builds in small reviewed increments. Any accepted-root closure must subsequently replay the accepted mapping, audit the full imported axioms and check source crosswalk/independent reviews; candidate `#print axioms` requests alone are insufficient.

**LCHECK1 independent semantic-review request:** inspect the exact /06 source blob `4ccc0a87b5453a4f992ff5b99c822014e3454713` and its mathematical proof invariant against CC-R5. Verify that the actual raw recurrence has not been strengthened, the signed/root nonzero domain is exact, the quotient-preserving induction does not change physical witness mid-proof, one-step parity and cyclic first-succ oddness are genuine, and repeated trivial/exact-period distinction remains separate. The /05 maximum-cut proof also needs a separate actual-byte review; LREUSE1 and LARCH1 supplied preparatory mathematical cut arguments, so they should not solely clear that authored code.

**LARCH1 consumer handoff:** conditional `RawCycle.exists_positive_of_one_root w hw hletters hD hdiv` returns an actual positive signed cycle and its original root equation; later `Rooting.rawCycle_exists_positive_legal_rotation` at the *same actual* c supplies the physical cut. LARCH1 must retain `hpos,hlo,hhi,hcut` as independently proved or caller-supplied source facts, not attribute the nontrivial strip to mere positivity or a rational profile. The final reduced endpoint theorem remains uncompiled.

## 4. Return

**State: `awaiting-resume`.** This substantive continuation delivered the missing candidate path-construction induction, root uniqueness, sign equivalence, local parity/exactness, a positive one-root existence wrapper, and 12 named diagnostic requests. Its source-only status is intentional: three of three previously authorized changed cloud checks were already consumed, and the current LCR1 checkpoint has not been recorded. The existing compiled branch remains untouched. A later explicit resume should inspect then-current LCR1/board changes, request no forbidden connector tree/branch calls, and—only after recorded check authority—stage/build the owned updated source and debug actual Lean failures. Independent semantic review, full cyclic exact-itinerary theorem, nontrivial strip, accepted-root assembly and trust/replay gates still remain.
