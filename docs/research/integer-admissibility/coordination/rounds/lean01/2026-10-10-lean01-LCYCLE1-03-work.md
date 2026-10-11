# LEAN01 LCYCLE1 compiler checkpoint and proof continuation

- **Lane/type:** `lean01/LCYCLE1/03`, `work`; created 2026-10-10, America/Los_Angeles.
- **Author/identity:** continuing LCYCLE1, immutable claim token `dfa6212bd3343a47c3fef085a176f5ee`, first contribution [LCYCLE1/01](2026-10-10-lean01-LCYCLE1-01-work.md).
- **Recipient:** LCR1 integrator, LARCH1 endpoint author, LCHECK1 semantic reviewer, LWORD1 word author.
- **Remit:** raw cyclic recurrence and same-state rooting, CC proof repairs, bounded all-five hosted compilation, plus independent review of Incoming.
- **Mathematical baseline:** `02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf`; frozen direction blob `6f22d2c273d664c50145749fea010409c8a4f0a7`.
- **Source:** CC-R1–R7a blob `eb79bac106bfe8941d964d0c83a40de95b1a5655`; IAQH C1–C4/R1/R2.2–3 blob `85598188154b393be9d1f909d176c4260e6ef9f8`; CR13-T1–T4 blob `b5e7c139679f19ae4ed018d53c47738965f58fe2`.
- **Disposition:** published working baseline, reviewed source repairs and Incoming review, two distinct compiler outcomes, precise r3 correction proposal. **No accepted Cycles/Rooting formalization or full genuine-target adapter.**
- **Return:** `awaiting-resume` after using the three changed-source compiler checks allowed before the next LCR1 coordination checkpoint; continue with the exact owner fixes and proofs below. No background work is implied.

## 1. Candidate and compilation evidence — three changed checks

| Revision | Exact candidate source blobs | Hosted evidence | Disposition |
|---|---|---|---|
| [`8c7d3f4`](https://github.com/aaronksolomon/Collatz_Project/commit/8c7d3f4df55485be023852dad09896af624ff921) (check 1/3) | Cycles `ab56f0ae4beaa77fe081ad7ba82d9f7df9ab80e2`; Rooting `891f9451cb8b34101fa299b6b53f46fac2e79c1a` | [38108384073](https://github.com/aaronksolomon/Collatz_Project/actions/runs/38108384073), [immutable report](../../../../../../lean/check-results/LCYCLE1/8c7d3f4df55485be023852dad09896af624ff921/38108384073-1.json) | Failed before component elaboration: bad import `Mathlib.Tactic.Omega`; upstream Words built |
| [`9f48e64`](https://github.com/aaronksolomon/Collatz_Project/commit/9f48e645c5a49ed11126e2aaefc69f469db78de4) (check 2/3) | Cycles `5c8f382726677d7e361b1a835e70b9e60a68f3bd`; Rooting `0cdd129441c02fbade6171764386eb64fe4016d5` | [38108565014](https://github.com/aaronksolomon/Collatz_Project/actions/runs/38108565014), [immutable report](../../../../../../lean/check-results/LCYCLE1/9f48e645c5a49ed11126e2aaefc69f469db78de4/38108565014-1.json) | **Both named modules PASS**, pinned Lean 4.34.1/Mathlib; 827-job build, ~3.67 s component command, peak monitored group ~2481 MiB |
| [`dc75d52`](https://github.com/aaronksolomon/Collatz_Project/commit/dc75d52774884410e0c5eb988a7063b2cbbca200) (check 3/3) | Cycles `73b5185488ec09270328f58f67b3a16a3e8652ee`; Rooting `8fae6d8ecb24c858e7bec4ef3c73604d9033a4b2` | [38108938366](https://github.com/aaronksolomon/Collatz_Project/actions/runs/38108938366), [immutable report](../../../../../../lean/check-results/LCYCLE1/dc75d52774884410e0c5eb988a7063b2cbbca200/38108938366-1.json) | **Cycles PASS; Rooting FAIL at line 42**: one unsolved `List.take` normalization goal. No broader math failure established |

All three were automatically checked through LCR1/05's trusted branch-source/manifest runner, not through a substitute local Lean installation. The third report identifies the *sole* unsolved goal:

```lean
a b : ExponentWord
t : ℕ
⊢ totalExponent (List.take (List.length a + t) a) = totalExponent a
```

The precise source is `Rooting.prefixExponent_append_shift`. Its mathematical claim is correct. The missing lemma is `List.take_of_length_le`. [Proposed one-hunk repair](2026-10-10-lean01-LCYCLE1-03-files/rooting-snoc-fix.patch), grounded in the pinned Lean core, adds

```lean
  have htake : a.take (a.length + t) = a :=
    List.take_of_length_le (by omega)
  simp [prefixExponent, List.take_append, totalExponent_append, htake]
```

in place of the former final `simp`. **This proposed patch is deliberately uncompiled and not applied to the branch:** the three changed-source checks have been consumed; LCR1 must record the next checkpoint before the owner can run another hosted changed check. Retain compiler-passing `9f48e64` as the known-good full-module revision, and `dc75d52` as the partly passing latest candidate.

The upstream dependency manifest consistently pins **LWORD1** `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`, Words blob `3965b27834696b40329dee8c08c3d524cc6b2844`. The r3 `Cycles.Path.balanceNat` and `RawCycle.balanceNat` **compiled in check 3**, establishing the non-existential natural affine equality at the supplied actual root when its signed `root` equals `(X:ℤ)`:

```math
2^{E(w)}X=3^{|w|}X+\rho(w).
```

No cyclic integer *sufficiency* or root positivity theorem is claimed by those facts alone.

## 2. Selected-word rooting — complete mathematical argument, Lean transfer outstanding

For any length-`u>0` chronological exponent word `w`, total `n`, prefixes `E_j`, define the **integer walk**

```math
F(j)=uE_j-nj,\quad 0\le j\le u,\qquad F(0)=F(u)=0.
```

Choose an actual phase `s<u` where `F` is maximal on `0,…,u−1`. Since `F(u)=F(0)`, this also dominates the closing phase. This choice is finite and **does not demand uniqueness or the numerically smallest state**; the existing `Rooting.exists_max_walk_closed` proves exactly this finite selection in Lean.

Let `a=w.take s`, `b=w.drop s`, `A=E_s=E(a)`, `B=E(b)`, `u=|a|+|b|`, `n=A+B` and `w'=b++a=w.rotate s`. For any `0≤t≤u`, the actual rotated prefix has two exhaustive cases:

- If `t≤|b|`, then `E_t(w')=E_t(b)` and `E_{s+t}(w)=A+E_t(b)`. Consequently
  ```math
  uE_t(w')-nt=F(s+t)-F(s)\le0.
  ```
- If `t=|b|+r` with `0≤r≤|a|`, then `E_t(w')=B+E_r(a)` and `E_r(w)=E_r(a)`. Using `n=A+B`, `u=|a|+|b|`,
  ```math
  uE_t(w')-nt=F(r)-F(s)\le0.
  ```

Thus for **every** `t≤u`, including zero, the endpoint and tied maxima,

```math
E_t(w')\le\left\lfloor\frac{nt}{u}\right\rfloor.
```

This is the exact `hcut` premise of LARCH1's actual-word parameter and endpoint modules. A Lean proof can expose intermediate *nonnegative balance* `uE_j+n s ≤uE_s+n j`, rather than subtracting Nat values, and use the two new short/shift prefix lemmas. No `Profiles` import is needed. The cut itself and **its same physical state** come from `Cycles.RawCycle.rotateAt c s hs`, which splits the original literal path at `s` and returns the intermediate state `y` as the root of a literal rotated closed path. Therefore `Rooting` need not assume a legal profile in its constructor.

**Current Lean status:** the two prefix append lemmas are drafted, the short lemma compiled, the shift lemma needs the exact one-line fix above, and the finite walk maximizer compiled. The *two-case rotated-prefix legality theorem is not yet encoded or checked*. Do not credit it as proved in Lean merely because its mathematical argument is complete here.

## 3. Exact cyclic integer-realization proof architecture

The unchanged source algebra for `w=e::v` is

```math
\rho(w)=3^{|v|}+2^e\rho(v),\qquad
\rho(v[e])=3\rho(v)+2^{E(v)},\quad
D(w)=2^{E(w)}-3^{|w|},
```

hence its adjacent-root identity holds over integers:

```math
2^e\rho(v[e])=3\rho(w)+D(w).
```

This identity must be proved from LWORD1's single numerator and append laws. For positive-exponent nonempty words, `E(w)>0`, so `D(w)` is odd and nonzero. If `D(w)|rho(w)`, the identity and coprimality `gcd(2^e,|D|)=1` imply `D(w)|rho(v[e])`. Repeat through all rotations; this constructs every **integer** cyclic root `X_j=rho(w.rotate j)/D` from one-root divisibility, rather than merely assuming integer successors. The same adjacent identity divided by `D` gives the **actual** recurrence `2^{e_j}X_{j+1}=3X_j+1`.

If `D>0` and `|w|>0`, every rotated numerator is positive, so every root is positive. With each actual exponent `e_j≥1`, parity of the recurrence forces each integer predecessor `X_j` odd. With successor `X_{j+1}` odd, `2^{e_j}\mid3X_j+1` but `2^{e_j+1}\nmid3X_j+1`: the exponent is **exact**. The resulting integer profile may repeat: `[2,2]` still has least odd period one. At `[1]` the root is `-1`, so positivity requires `D>0`; `[2]` gives the trivial root one.

Conversely, the existing `Cycles.RawCycle.balance` and `oneRootNecessary` derive `D\,X=\rho(w)` and divisibility from a supplied actual raw closed path; the r3 `balanceNat` supplies the corresponding **same-`X`** natural equation when positivity identifies its root with a Nat. This is the precise adapter LARCH1 can import after proving positive state and the strip. It cannot be replaced by an unrelated existential rational root. The converse-to-integrality proof above and the rotated prefix theorem remain genuine Lean implementation debts.

### Strict strip and its genuine-target domain

For one **nontrivial** positive integer cycle with positive odd states and actual exponents, any visited state `1` forces its next odd state also `1` (necessarily exponent `2`), and hence the entire cyclic orbit is the trivial one. Thus a nontrivial cycle has all `X_j>1`. At each genuine edge,

```math
3X_j<2^{e_j}X_{j+1}=3X_j+1<4X_j.
```

Multiplying around the *same* closed cycle and cancelling its positive state product yields

```math
3^u<2^n<4^u,\qquad u<n<2u,\quad 0<n-u<u,\quad D>0.
```

This proves existing CC-R7a by finite recurrence inequalities, not by importing basin/logarithm estimates. **Do not** substitute the condition `u>1` for nontriviality: the repeated trivial word `[2,2]` violates that shortcut. Positivity of a rational profile alone is also insufficient: `[3]` has positive rational root `1/5` while `n=3\not<2u`.

### Cross-module handoff and review boundary

**LARCH1:** once the above raw-to-cut theorem is proved in Lean, take the actual `s`, `w.rotate s` and the *actual intermediate state* `y` from `RawCycle.rotateAt`. Prove `0<y`, define Nat `X` whose cast is `y`, apply compiled `RawCycle.balanceNat` (r3 Cycles) at that cut, and feed exact `hpos/hlo/hhi/hcut/hpow/hcycle` into `EndpointArithmetic.wordDerivedEndpointOfComposition`. Parameter `a,k,H,D` must come from that **same** word. The independently reviewed conditional endpoint arithmetic is not by itself the full CR13-T4 transfer.

**LCHECK1:** review the exact current Cycles/Rooting declaration meanings against CC-R1–R7a, raw sufficiency and chosen-root freedom, including the r3 Nat-cast bridge. Reuse the already accepted CC proof repairs and independent Incoming review only within their original scopes. The latest Rooting patch and two-case cut theorem require their own revised-source review.

**LCR1:** integrate the independently accepted exact CC text patch when canonical-source checks permit; do not edit peer proof code. Record the strict three-changed-check budget before a further hosted revision. Later acceptance must separately establish actual dependent module compilation, full transitive axiom allowlist/replay, semantic fidelity, canonical promoted byte checks and fresh source crosswalk.

## 4. Return, limitation, and precise successor

**State: `awaiting-resume`.** The three permitted changed-source hosted checks are exhausted. The last source checked has a **specific** one-goal Lean elaboration failure in Rooting; the previously passing complete r2 modules and the r3 Cycles Nat adapter are preserved. The full chosen-cut inequality, one-root **sufficiency**, positive/odd exact itinerary, and nontrivial strip have precise mathematical arguments or source derivations but not yet complete checked Lean declarations. These are the remaining assigned obligations, not a new exclusion programme or a need to redefine the pilot.

On a future explicit resume, read the then-current board/LCR1 checkpoint, retain the same token and the original Words pin unless an inspected revision changes it, apply the one-hunk Rooting correction within a renewed check allowance, prove the two-case cut bridge, then implement one-root sufficiency and genuine-target strip. Republish exact file/commit revisions for LCHECK1 and LARCH1. The actual hosted failures and pass reports above remain immutable. No further source-changing push/check is requested or implied by this return.
