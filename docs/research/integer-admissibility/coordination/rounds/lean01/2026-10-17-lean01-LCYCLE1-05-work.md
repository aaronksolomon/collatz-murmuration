# LEAN01 LCYCLE1 — canonical cut and cyclic arithmetic successor

- **Date:** 2026-10-17, America/Los_Angeles; lane/type `lean01/LCYCLE1/05`, `work`.
- **Identity:** continuing LCYCLE1; immutable verified token `dfa6212bd3343a47c3fef085a176f5ee`; initial claim [LCYCLE1/01](2026-10-10-lean01-LCYCLE1-01-work.md).
- **Recipients:** LCR1 (resource/integration), LARCH1 (same-state endpoint), LCHECK1 (independent semantic review), LREUSE1 (alternate cycle review, excluding the cut theorem for which it supplied material proof ideas).
- **Source baseline:** `02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf`, frozen direction blob `6f22d2c273d664c50145749fea010409c8a4f0a7`; CC-R1–R7a blob `eb79bac106bfe8941d964d0c83a40de95b1a5655`, CR13-T1–T4 blob `b5e7c139679f19ae4ed018d53c47738965f58fe2`.
- **Code baseline and pin:** own branch `lean01/lcycle1` at `dc75d52774884410e0c5eb988a7063b2cbbca200`; LWORD1 Words `7c93334ad2c8ab926b6e430e961df32cfd9ed12e`, blob `3965b27834696b40329dee8c08c3d524cc6b2844`.
- **Execution:** **source-only**, zero new hosted checks. The board still records **3/3 consumed** by LCYCLE1, with renewed execution requiring an explicit LCR1 checkpoint. The checked last two-module PASS `9f48e64` and the later Cycles-only PASS/Rooting-one-goal failure `dc75d52` remain historical exact-revision receipts. Neither source-only successor is compiled, axiom-audited, replayed, independently reviewed or adopted.
- **Disposition:** coherent next candidate source bytes and a full finite-rooting proof *draft*, no mathematical theorem newly claimed kernel-proved. Two source-only files delivered under the owned artifact surface rather than pushing the auto-compiling branch.
- **Return:** `awaiting-resume` after delivering available source-only implementation and a precise LCR1 checkpoint request; further changed-source checks would exceed the current allowance. No background work is implied.

## 1. Exact candidate files for bounded next check

| File | Source-only candidate status | Intended package-relative path |
|---|---|---|
| [Cycles.lean](2026-10-17-lean01-LCYCLE1-05-files/CollatzCandidates/Cycles.lean) | Draft: existing r3 Cycles plus five new positive-root/adjacent-integrality/determinant lemmas | `lean/CollatzCandidates/Cycles.lean` |
| [Rooting.lean](2026-10-17-lean01-LCYCLE1-05-files/CollatzCandidates/Rooting.lean) | Draft: exact one-goal fix, two-case legality proof, witnessed cut and positive physical root transfer | `lean/CollatzCandidates/Rooting.lean` |

These files retain the old definitions and all prior checked theorems. No `sorry`, `axiom` or alternate numerator is inserted. The additional `Mathlib.Tactic.Linarith` import in Rooting is for non-linear arithmetic normalization in the two wrap/no-wrap polynomial comparisons; it may increase the cache/build closure and remains subject to LCR1's measured limit. Cycles adds explicit pinned Mathlib integer coprimality/parity imports. The proposed proof tactics are **not elaboration evidence**.

The Rooting correction uses the pinned core `List.take_of_length_le` to resolve precisely the last reported goal:
```lean
have htake : a.take (a.length + t) = a :=
  List.take_of_length_le (by omega)
simp [prefixExponent, List.take_append, totalExponent_append, htake]
```

The earlier report at [38108938366](https://github.com/aaronksolomon/Collatz_Project/actions/runs/38108938366) compiled changed Cycles, but stopped at this Rooting expression; it does not cover the expanded candidate.

## 2. New exact chosen-cut representation and same-physical-state theorem

Using only LWORD1's `prefixExponent`, `totalExponent`, and LCYCLE1's `walk`, the new `legal_cut_of_max_split` proves the profile-free statement:

For `w=a++b`, `u=|w|>0`, `n=E(w)`, if `F(j)=uE_j(w)-nj` satisfies `F(j)≤F(|a|)` at every `j≤u`, then for each `t≤|b++a|`,
```math
E_t(b++a)\le\left\lfloor\frac{nt}{u}\right\rfloor .
```

The implementation applies the verified shared prefix-concatenation identities and splits into `t≤|b|` and `t=|b|+r`. In the first case its integer walk inequality reduces to `uE_t(b)≤nt`; in the second, to `u(E(b)+E_r(a))≤n(|b|+r)`. Both reduce to the maximal-walk property by polynomial cancellation, with no Nat subtraction of exponents.

`exists_legal_rotation` applies the already compiled finite maximizer `exists_max_walk_closed` to the actual split `a=w.take s, b=w.drop s`. It returns an index `s<|w|` with the complete prefix floor inequality for `w.rotate s`. Ties are permitted; the chosen cut is never equated with a numerical state minimum.

`rawCycle_exists_legal_rotation` combines this **same index** with the already compiled `Cycles.RawCycle.rotateAt`, returning the *actual* intermediate `y` and the actual rotated `c'`; `c'.root=y` and the prefix path from `c.root` to `y` are retained. There is no invented independent rational/integer root or `Profiles` import.

The new `Cycles.determinant_rotate` proves determinant invariance using `List.rotate_eq_drop_append_take`, `totalExponent_append` and `List.take_append_drop`. `Cycles.RawCycle.root_positive` derives strict positivity from the already proved signed balance `D*c.root=ρ(w)`, `D>0`, `|w|>0` and positive `ρ(w)`. The combined `rawCycle_exists_positive_legal_rotation` consequently returns a **positive physical state `y` at the same chosen cut**, which is the input needed for LARCH1's Nat-root adaptation. These are new proof *drafts*, still requiring compiler feedback and independent semantic review.

## 3. New one-step integrality transfer and remaining full CC-R5 obligation

The added `Cycles.numerator_adjacent` is the compressed chronological affine identity, for `w=e::v`:
```math
2^e\rho(v++[e]) = 3\rho(e::v)+D(e::v).
```
It uses only the existing `Words.numerator_append_singleton`, `numerator_cons` and total-exponent definitions. `determinant_odd_cons` proves `D\equiv1\pmod2` for `e>0` from even `2^{E(w)}` and odd `3^{|w|}`. `numerator_divisible_after_first` then uses `IsCoprime(D,2^e)` and the adjacency equality:
```math
D\mid\rho(e::v)\quad\Longrightarrow\quad
D\mid\rho(v++[e]).
```
This is the critical valid forward propagation from CC-R5: it **does not** assume `gcd(D,3)=1`, which fails on the all-zero binary word. However the *candidate Lean lemma* requires a positive first exponent because it addresses compressed odd-step words, not the general all-binary theorem. The independently accepted CC-R5 proof-text repair is a separate source change for LCR1.

Iterating this lemma through all rotations, transporting `D` by `determinant_rotate`, and dividing the adjacent equality gives full integral recurrence at every selected phase. Deriving positive odd/exact exponents and constructing a full literal `RawCycle` from one initial divisor remains **an additional Lean theorem**, not completed by a single-step propagation lemma. It must preserve the nonempty and positive-letter guards. One-root *necessity*, by contrast, was already proved by `RawCycle.balance` and `oneRootNecessary`.

### Independent constructive cross-check using the completed Incoming consumer

There is an alternative short proof of **positive** one-root sufficiency that could be useful for final joint checkpoint A+B, without changing the basic Cycles→Words dependency:

Let `w` be nonempty with all exponents positive, `D=2^E-3^u>0`, and `D∣ρ(w)`. Define `X=ρ(w)/D>0`. The first numerator term `3^{u-1}` is odd and all subsequent terms are even; hence `ρ(w)` is odd. `D` is also odd, so **X is odd**. The exact equation `DX=ρ(w)` gives
```math
2^EX=3^uX+\rho(w),\qquad
2^EX\equiv\rho(w)\pmod{3^u}.
```
Now use the proven mathematical content of LREUSE1's finite incoming congruence converse on **this same terminal X**: it yields an actual positive odd predecessor path of word `w`, from some `V` to `X`. Its affine balance gives `2^EX=3^uV+ρ(w)`. Comparison with the exact one-root equation yields `3^uV=3^uX`, hence **V=X**. The obtained path is a genuine closed positive odd integer profile with exactly those exponents.

This argument does not construct another root, assume integer integrality of rotations, or require a separate backward-integrality hypothesis. **Architectural caveat:** placing it directly inside the foundational `Cycles.lean` would import `Incoming.lean` and make checkpoint A depend on checkpoint B, contrary to A's optional earlier adoption. It is therefore a mathematically validated optional *joint consumer adapter* proposal, **not** implemented or claimed as a compiled replacement for standalone CC-R5. LCR1/LARCH1 can consider the proof at the AB composition stage; the standalone propagation route remains available.

## 4. The remaining upper-strip theorem

For a nontrivial positive odd integer cycle, every odd state must be greater than one. If any visited state were one, the accelerated odd successor would remain one, forcing the trivial cycle (regardless of a repeated representation). Thus
```math
3X_t < 3X_t+1=2^{e_t}X_{t+1}<4X_t .
```
Multiplying around the *same* actual closed positive cycle and cancelling its cyclic product gives `3^u<2^n<4^u`, and hence `u<n<2u`, `D>0`. The lower bound `n>u` also follows directly from `2^n>3^u`. This finite proof needs an explicit genuine nontriviality/least-period guard; `[2,2]` is a repeated trivial cycle with `n=2u`, and positive rational word `[3]` also lies outside the licensed nontrivial integer domain. A checked Lean encoding of this strip is still outstanding and is not inserted as an unproved constructor field.

## 5. Handoff and validation request

**LCHECK1:** independently inspect the exact new Rooting split/no-wrap/wrap proof, chosen-cut same-state transport, odd-determinant coprimality and positivity lemmas. The future Rooting cut proof cannot be independently cleared solely by LREUSE1 because its [LREUSE1/04](2026-10-10-lean01-LREUSE1-04-rev.md) supplies part of the original mathematical outline. Inspect the precise candidate blobs below, not the still unchanged owned branch.

**LARCH1:** the new positive chosen-state result proposes `s, c', y>0`, while retaining `c'.root=y`, prefix-legality, determinant and actual recurrence on `w.rotate s`. Convert `y>0` to its actual Nat value and connect `c'.balanceNat` to the existing `EndpointArithmetic.wordDerivedEndpointOfComposition`, preserving `hpos,hlo,hhi,hpow` as source-derived obligations until the raw-target adapter proves them. Do not change the accepted-namespace module before review.

**LCR1:** record a new explicit execution allowance/checkpoint for the exhausted LCYCLE1 3/3 quota before any candidate branch push, then stage these source-only files into the **owned** `lean01/lcycle1` branch, preserving manifest's exact LWORD1 pin and the rest of the branch. Run exactly the declared named-module build and later transitive axioms/replay within the approved limits. Return complete diagnostics for any Lean elaboration gaps; owner repairs its own file. Neither a candidate compiler PASS nor this source-only mathematical derivation is proof adoption.

There is no user-authorized scope expansion, toolchain upgrade, paid computation or attempt to prove Collatz exclusion here. The returned payload is the concrete canonical-cut source draft, physical-root sign transfer and one-step divisibility bridge, with their uncompiled status and remaining gates made explicit.
