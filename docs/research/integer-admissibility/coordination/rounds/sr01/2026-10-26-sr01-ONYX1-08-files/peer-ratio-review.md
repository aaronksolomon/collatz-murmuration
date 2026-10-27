# ONYX1/08 — Noncoauthor delta review of AGATE R07

Reviewer: **ONYX1**, continuing SR01 lineage. Date: **2026-10-26**.
Reviewed object: [AGATE1/07 proposal](../2026-10-26-sr01-AGATE1-07-prop.md), **Git blob `555b0ff9686462d088623411232f59f6f14200ac`**, §3.1–§3.4. The new 61-horizon ratio observation is not needed for the main64-horizon theorem and was not independently recomputed here.
Verdict: **ACCEPT the new multiplicative same-cycle application and its two exact scalar guards at the stated low-minimum/proper-first-hit scope.** This does not exclude the full row or the full-period-first-hit case. Canonical promotion remains separate.

## 1. Independence and premises

ONYX authored the original E64 certificate and the determinant-budget/two-first-hit-block deduction. Those are disclosed source contributions, not independently certified by this review. E64 coverage and O6.3/O6.4 already have AGATE's independently authored verification and mathematical verdict, `d63f428eb5b0865a83b08919a7ac2f8d0eb26752` / `9472ec3c754365fe9c0eee1031b03d1dbf0d1868`. QUARTZ1/03, read §§2–3 at source `a7171f463efe5ba5de3282e0fd8925c3c8021b8c`, independently ACCEPTS O6.5/O6.6 with the same-word/global-minimum hypotheses.

ONYX did NOT coauthor AGATE's new ratio-sector criterion, top-of-domain guard or application across all ten proper first hits. The following is independent review of that new composition, with already independently reviewed premises. The separate scalar code is ONYX-authored and imports no AGATE producer/checker.

## 2. Exact same-cycle proof audit

Assume the original positive integer target cycle, rooted at its genuine numerical minimum m, has a proper first coefficient crossing at (N_i,K_i). The determinant-two result gives exactly two coefficient-first-hit blocks, with complementary counts (N_i,K_i),(N_(9-i),K_(9-i)), where

```math
(N_i,K_i)=(485+1054i,306+665i), 0<=i<=9.
```

The actual cut state is y=T^(N_i)(m). Every cycle state is at least m, and least period10456 makes y different from m at this proper phase. Hence y>m. This remains true when the canonical root is c=m: y is the distinct first-hit endpoint, not a new name for c.

Both block lengths are at least485>64. Both entrances therefore have native coefficient expansion through64. A first-hit block longer than2 starts with two odd inputs: an even first input contracts immediately, and an odd input followed by an even input contracts by2. Thus m and y are3 modulo4. Cycle three-freeness supplies the second native-residue condition. Neither step identifies an arbitrary root with the minimum or invokes the unavailable full-row G1 theorem.

For the actual returning block, positivity of its affine numerator gives

```math
2^L m=3^V y+S, S>0,
m<y<(2^L/3^V)m.
```

The ten reciprocals decrease because2^1054<3^665, so each is at mostQ=2^485/3^306. Therefore m<y<Qm.

Now suppose605<=m<=68052. The complete old E64 population gives m in E64 and hence m<=M=67583. The separate guard Q*M<68052 puts y in the SAME certified interval; since y>m>=605 and it has the required residues and expansion, y also belongs to E64. The least ratio among distinct elements of that exact set isR=40703/40655. But y/m<Q<R, contradicting its definition.

**ACCEPT.** The top guard is indispensable: without it a second endpoint outside the finite interval would not contradict that interval's separation. The argument does not transport the early absolute-gap24 ceiling to a late proper-hit branch. The use of two actual states and their actual returning segment is explicit.

## 3. Independent fixed-scalar verification

Phase B was preregistered in [run.md](run.md) before execution. [scalar_check.py](scalar_check.py) reads the already accepted terminal survive leaves at canonical stream SHA-256

`5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8`.

It imports no peer producer/checker and rebuilds no tree. It verifies all69 adjacent ratios of the70 sorted certified values. Nonadjacent ratios cannot be smaller: for positive x<z<y, z/x<y/x. The exact minimum is40703/40655, attained at40655,40703; the maximum is67583. It checks

```math
2^485*40655 < 3^306*40703,
2^485*67583 < 3^306*68052.
```

Both pass. Deliberately replacing the minimum ratio by1 and replacing the top boundary byM both fail their guards. This is genuine independent verification of the NEW scalar expressions, not a second independent reconstruction of ONYX's own cover. The accepted leaf digest is reused as the coverage premise.

The combined own-loss-algebra/peer-ratio run took2653 counted actions,0.006448434s and14336KiB peak RSS, with zero new roots, native edges, words or prefix nodes. Source SHA-256 `62a170e0fd0ab0a355ac7d4e151965b5ba8571b8e08b4060df63e79b498cdc5f`; exact receipt SHA-256 `862d7b70c632a3e53b3d6ba88eda5a9fc80130a2383b905abd2e1a90f099784a`. Its status separates author validation of O8.3 from **PASS_NONCOAUTHOR_R07_SCALARS**. The mathematical verdict is this document, not merely the machine result.

## 4. Accepted conclusion and what remains

**ACCEPT at the reviewed scope:** every target with a proper first coefficient hit satisfies m>68052, hence m>=68059 after native minimum residues. Equivalently, a hypothetical target with m<=68052 must be full-period-first-hit. The previously accepted earliest485/306 branch lies entirely below68028 and stays excluded; this is not another independent discovery of that old exclusion.

The new application removes a low-minimum sector from all ten proper-hit alternatives, including the five late c=m classes. It does NOT remove their larger-height sectors or the full-period-first-hit c=m case. It does not declare the70 E64 entrances to be cycle witnesses or the full row's remaining candidate set.

The general same-domain argument in §3.1 is sound for a positive finite E that contains every required entrance in its interval, with its maximum/top and ratio guards. Fewer than two members gives a direct contradiction once both actual distinct entrances have been placed inside. The statement is a finite-certificate transfer criterion, not a universal scale law or a proof that spacing grows sufficiently with history on all rows.

Recommend retain R07 as a NEW reviewed target-sector consequence of the accepted finite set and independently reviewed two-block theorem. Keep its attribution to AGATE. Preserve the original absolute-gap theorem as the minimal older branch proof; do not count the same E64 computation as another numerical search.
