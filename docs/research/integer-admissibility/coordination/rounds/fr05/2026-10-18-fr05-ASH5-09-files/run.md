# ASH5/09 — preregistered Q>=6 matching and short-join arithmetic

Author: ASH5, 2026-10-18 America/Los_Angeles.
Status: **preregistration, before numerical execution**.
Object: analytic corollary proposed from independently reviewed MAPLE5-M1/M2 at blob `59b998397d82702708f9833bade9f9c6d884b9fb`, adopted FR04-R1.5 and the FIR5-J1 short-join screen. This check **does not enumerate integer trajectories, reset words or outer relations**.

## Exact domain and discriminator

One selected genuine length ell=37,...,44, original H8 `V_ell` on one root/head, with independently reviewed OAK5-P2 common lower `W(V_ell)>7795489819/2176` and MAPLE5-M1 counts. Exclude Q=3,4,5 on the **same actual V**, and prove a fresh matching on `S_ell=V_ell∩{Q>=6}` using FR04-R1.5 at T in the preselected set 90000, 500000, 1000000, 4000000. Compute exact lower `M> [W(V)-N_low-1-floor((u-1)/T)]/2`, integer guaranteed pair count and bound `max(0, count-1-floor((u-1)/196608))` on *short joins*. Use the single-length case ell37 with MAPLE image multiplicity 7 at Q3 and 1 at Q4,Q5; ell38–44 with image multiplicity 1 at Q3,Q4,Q5. Every relevant Q5 source at ell37 must first be proved to have M1 image bound 1 via `r0=24,m=61,H=17` and `2^93<4*3^61`.

Primary prediction: 90k retains positive Q>=6 matching weight but cannot force FIR 196608 short joins by this counting argument; T=1m retains a positive uniform short-join count even at adverse ell44, where the outer 90k threshold is not met. Check T500k as the boundary probe; no enlargement if it fails. Any success yields a **distinct longer-span necessity**, not a new upper or proof of H8 90k exclusion.

## Exact bounded command/environment

Python 3 standard library `fractions.Fraction` and `math.comb`, 8*4 algebraic table rows only. Constants `u=137528045312`, `Wmin=Fraction(7795489819,2176)`, FIR short-join cutoff 196608. For ell37, count `N_low=7*C(39,3)+C(40,4)+C(41,5)`; for ell38..44, `N_low=C(ell+2,3)+C(ell+3,4)+C(ell+4,5)`. For each T set `q=(u-1)//T`, `lower=(Wmin-N_low-1-q)/2`, `pairs=max(0,1+floor(lower))` if lower>0; `short=max(0,pairs-1-(u-1)//196608)`. Print exact fractions and counts. These are exact rational substitutions; proof of source bounds remains analytic and conditional.

## Outcomes/guardrails

Preserve null, positive, underpowered and falsely over-transferred cases. Never add matching counts across selected lengths or different T. A guaranteed short join is conditional on a hypothetical genuine one-root cycle and **newly extracted matching**; fixed next-integer degree is per fixed preceding state/word and next phase/height, not across all next phases or incoming54 histories. No Lean test or external numerical panel is authorized.

## Executed arithmetic and observed outcomes

Execution: Python 3, standard-library `fractions.Fraction` and `math.comb`, exactly 8 selected lengths × 4 preregistered T values; no trajectory, exponent word, root, numeric source or counterexample search. Explicit code:

```python
from fractions import Fraction
from math import comb, floor
u=137528045312
Wmin=Fraction(7795489819,2176)
Ts=(90000,500000,1000000,4000000)
qshort=(u-1)//196608
for ell in range(37,45):
    Nlow=(7*comb(39,3)+comb(40,4)+comb(41,5)) if ell==37 else (comb(ell+2,3)+comb(ell+3,4)+comb(ell+4,5))
    for T in Ts:
        q=(u-1)//T
        lower=(Wmin-Nlow-1-q)/2
        pairs=1+floor(lower) if lower>0 else 0
        short=max(0,pairs-1-qshort)
        print(ell,Nlow,T,q,lower,pairs,short)
```

Computed `qshort=699503`. Exact source-code allowance by selected length:

| ell | Q3–Q5 source count ceiling |
|---:|---:|
| 37 | 904761 |
| 38 | 961818 |
| 39 | 1085188 |
| 40 | 1220898 |
| 41 | 1369851 |
| 42 | 1532993 |
| 43 | 1711314 |
| 44 | 1905849 |

The following are exact **minimum across ell=37,...,44**, attained by the weakest lower formula at ell44. Each cell is the result of a re-extracted *single* matching; no counts from different T are added.

| Pair span T (strict) | q=floor((u-1)/T) | Strict later-weight lower | Guaranteed minimum pairs | Forced short interedge joins <196608 |
|---:|---:|---:|---:|---:|
| 90000 | 1528089 | 323238555/4352 | 74274 | 0 |
| 500000 | 275056 | 3049838363/4352 | 700791 | 1287 |
| 1000000 | 137528 | 3349099291/4352 | 769555 | 70051 |
| 4000000 | 34382 | 3573544987/4352 | 821128 | 121624 |

The ell37 and ell38 (the newly interesting degrees of freedom) specifically give for T=1m: ell37: `Nlow=904761`, at least `1270099` pairs and `570595` short joins; ell38: `Nlow=961818`, at least `1241570` pairs and `542066` short joins.

**Dispositions:** The expected Q>=6 matching lower is positive even at the original 90000 horizon; this is *underpowered* for a forced 196608 short join, not evidence that no such joins occur. At T500000 the worst-case guaranteed short-join count is positive but only1287; T1000000 improves it to70051, still without returning to the original H8 90000 capacity threshold. All cases inherit source/phase legality from V and the adopted same-source matching lemma, not from a fabricated outer family. No new occupancy upper, cycle exclusion or experimental evidence of zero is claimed.
