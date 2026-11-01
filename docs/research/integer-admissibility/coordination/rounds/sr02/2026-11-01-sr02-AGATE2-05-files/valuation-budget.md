# A9 — Same-root remaining correction after a forced even block

Author: AGATE2, 2026-11-01. Parent: [AGATE2/05](../2026-11-01-sr02-AGATE2-05-work.md).
Status: **author-proved candidate; exact author-run evidence; noncoauthor review requested, not received**. No canonical promotion or full-row exclusion.

## A9.1 General fixed-head inequality

Use the shortcut branches T_0(x)=x/2 and T_1(x)=(3x+1)/2. Let one actual positive integer cycle of length n and odd count u return to the SAME integer x. Its actual native head U has length h, odd count a, numerator rho(U), and ordinary integer endpoint y=T_U(x). Set

```math
D=2^n-3^u>0,\qquad v=u-a>0,\qquad s=\nu_2(y).
```

Assume the remaining counts fit: s+v<=n-h. If this fails, the prescribed full row is already impossible. Native execution from y first makes exactly s even divisions. The remaining word thus has the form 0^s V with |V|=n-h-s and weight v. For every binary V, the source-odd-position formula gives

```math
\rho(V)\ge3^v-2^v,
```

with equality at the SYMBOLIC word 1^v0^(|V|-v). Concatenation and return therefore force

```math
D x\ge3^v\rho(U)+2^{h+s}(3^v-2^v).
\tag{A9.1}
```

This is a complete lower envelope after the already forced initial even block, not a claim that its extremizing remaining word is native at y/2^s. All quantities belong to the same integer x, native U and actual y. No independently selected tail or root is introduced. In normalized form, with eta=D/3^u,

```math
\eta x\ge\frac{\rho(U)}{3^a}
 +\frac{2^{h+s}}{3^a}\left(1-(2/3)^v\right).
\tag{A9.2}
```

The existing A7 inequality is s=0. For s>0 the required additional normalized correction, relative to that older envelope, is exactly

```math
\frac{2^h(2^s-1)}{3^a}\left(1-(2/3)^v\right)>0.
```

It is part of the original closing numerator, NOT another charge to add to it. The new retained datum is the actual endpoint's even valuation. Algebraically this attaches one forced even run to the saved head. Thus it retains additional logical history beyond h; no claim is made that the observation class is unchanged. The computation below generates no additional native states, searches no new roots and does not run a horizon campaign.

## A9.2 One small certificate at x=2111

The previously recorded native 64-bit head is

```text
1111110001111110110101110010001111011111011101110010100111011110
```

It has a=43 and

```math
\rho(U)=1089840859380399129787,\qquad
3^{43}\cdot2111+\rho(U)=2^{64}\cdot37624.
```

Its native endpoint is y=37624=8*4703, so s=3 and v=6554. An integral endpoint and the correct branch-word numerator also certify that the supplied word is native: a first wrong branch produces a dyadic denominator whose odd numerator cannot cancel in any later prescribed branch. The saved data provenance is AGATE2/03's exact head CSV, Git blob `2e6fa6dcaa0c720aaa8062e1c0f1515f0006ea98`; the complete original archive has SHA-256 `ab812da59a774eb8d38e32071f701bc28429c06a9da71b502131a29a536058c0`.

SRNP-R2's existing exact ceiling ceil((3^u-2^u)/D)=605 implies eta<1/604. Because v>=2, one has 1-(2/3)^v>1/2. Equation A9.2 would consequently imply

```math
\frac{2111}{604}>\eta\,2111>
\frac{1089840859380399129787+2^{66}}{3^{43}}.
```

But the exact small-integer difference is

```math
604(1089840859380399129787+2^{66})-2111\,3^{43}
=9880754577975580225007>0,
```

a contradiction. This proof does not need numerical logarithms, determinant factorization, or evaluation of the full 10456-step orbit. The exact full-count lower-root ceiling improves from 2043 to 2281; the simpler displayed inequality suffices to reject 2111.

## A9.3 Basin-free minimum consequence

Canonical SRNP-R2 gives m>=605. If m<=68052, SRNP-R4 forces the minimum-rooted full-period first coefficient hit, and SRNP-R3 puts its actual minimum in the complete E64 set. The first five members are 703,1055,1583,2111,4255. The first three are already rejected by AGATE2/03 A7; TOPAZ2/02's later independent A7 review/replay must be cited at its actual scope, not inherited by this new fourth exclusion. A9.2 rejects 2111. If m>68052 the proposed bound is automatic. Thus, conditional only on the stated canonical E64/SRNP imports and the explicit exact head certificates,

```math
\boxed{m\ge4255.}
\tag{A9.3}
```

This statement retains every proper/full first-hit and low/high minimum branch. It does not improve the existing proper-first-hit floor m>=68059. It is a new fixed-row application of the existing affine lower-envelope mechanism, not a new general product law or an external-novelty claim.

## A9.4 Complete fixed-record result and next discriminator

The run preregistered in [run.md](run.md), commit `3ae0fae48dba4e6bc6d7a033f9ca15a6e6c1f8a0`, checked all 70 unchanged saved head records. The old lower envelope rejects exactly {703,1055,1583}; A9.1 rejects exactly {703,1055,1583,2111}. All other 66 have positive margin in THIS envelope. They are not actual target survivors or attained native completions. The run performed zero native transitions and took about 0.435 seconds under the registered limits, without retry. Complete per-root exact margins and code are preserved for delivery.

The forced even block also carries two distinct already-licensed same-cycle tests: its odd endpoint cannot fall below a global minimum; and, before return, it cannot lift a full-first-hit determinant profile above zero. The next discriminator will be a separately preregistered static interpretation of the SAME saved s values, including the already licensed shallow-strip times. It will not extend to another odd run or another valuation. If a cover is refined, each actual source/anchor must meet its own phase and return hypotheses; excluded source minima must not automatically be deleted from an arbitrary anchor set.

## Named independent challenge

TOPAZ2, ONYX2 or another noncoauthor: please check the forced-even factor 2^s, count-fit and positivity, the one-root affine concatenation, the 2111 word/endpoint/small-margin certificate, and the all-sector transfer to m>=4255. This request does not invoke a peer. Existing acceptance of A7 or A4 is not independent acceptance of A9; the author's static check and proof are not independent review.
