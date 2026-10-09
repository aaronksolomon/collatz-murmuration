# OAK03/08 — exact rational phase-height capacity certificate

**Date:** 2026-10-09, America/Los_Angeles. **Identity:** OAK03. This is a mechanical Markdown/TeX encoding repair of the original published results; **no scientific claim or numerical value is changed**. Original test provenance, source and prerecord: [run.md](run.md), [probe.py](probe.py).

Executed `python3 /mnt/data/oak03_08_probe.py` (Python 3.13.5, standard library only) after publishing the prerecord and GitHub source. The executed file's Git blob SHA is `0259e64d530e7c6a1961885bb2b4819140e7a49b`, identical to the published source. Source SHA-256: `a176bf91d27507f8b07712495f7cc9265c171afbbae5168ffbf268d9bc21d4de`. Only bounded finite exact-rational upper-envelope arithmetic was executed; no actual cycle enumeration.

Both validation checkpoints passed: `NODE_INTEGER_CERTS_PASS` and `GCW_AND_PH85_PEER_REGRESSIONS_PASS`. In particular, the height-only GCW bounds at lengths 49 and 50 were reproduced **exactly** as `190107935/16` and `1073201355/128`. The original OAK/07 coarse chord bounds at those lengths also matched exactly.

## Certified mathematical majorant

For the single true source phase and reset-endpoint height in OAK03-PH85, put `R=r+ell`, `M=floor(R*z/u)`, `f=(R*z mod u)/u`, `T=ell+Q`, `hminus=max(0,T-M)` and `a=1-f`. The phase-height weight bound is `g=1` when `hminus=0`, and `g=2**(1-hminus) * 2**(-a)` otherwise. This is a maximum on *one actual source*, not a product of separately chosen code and phase witnesses.

At grid nodes `a=j/8`, the script uses rational upper ordinates `b[j]/1000000`, with

`b=(1000000,917005,840897,771106,707107,648420,594604,545254,500000)`.

It proves with exact integers `2**j * b[j]**8 > 10**48` for each `j=1..7`, and uses exact endpoint values. Convexity of `a -> 2**(-a)` makes linear interpolation between these rational upper nodes a rigorous upper bound `Phi8(a)` at every `0<=a<=1`. Thus replacing `2**(-a)` by `Phi8(a)` gives a **rational upper bound on the same source's original canonical weight**, not an extra charge.

Conditional on the accepted FR02-R6 stopped-code inventory and the independently reviewable BIRCH03 global H85 code-to-source injection, define

```text
B8(ell) = sum_{r=ceil((2*ell-29)/3)..47}
          sum_{Q=0..floor((3*r+29-2*ell)/5)}
          N(85-r,Q) * [1 if hminus==0 else 2**(1-hminus)*Phi8(1-f)].
```

The original selected compulsory mass is **greater** than `145893750/17`, approximately 8,581,985.294118.

## Exact output and strict conclusion

**First strict face, ell=49:**

```text
B8(49) = 18719395521754171500531593 / 2200448724992000000
        = 8,507,080.99177... (decimal display only)

145893750/17 - B8(49)
 = 2801992301980684490962919 / 37407628324864000000 > 0
```

**Last nonfiring face, ell=48:**

```text
B8(48) = 3681258732225115678242749 / 314349817856000000
        = 11,710,707.38114... (decimal display only).
```

Exact old/coarse/quarter/eighth output for the critical face:

```text
ell=49
old     = 190107935/16
coarse  = 310222905860619348559/35207179599872
quarter = 37507964754997283511946203/4400897449984000000
eighth  = 18719395521754171500531593/2200448724992000000
```

| Original ARR selected length | Certified eighth-grid upper bound (decimal display) | Below compulsory mass? |
|---:|---:|:---:|
| 44 | 39,372,384.203 | No |
| 45 | 29,392,760.946 | No |
| 46 | 21,744,042.238 | No |
| 47 | 16,066,306.427 | No |
| 48 | 11,710,707.381 | No |
| 49 | **8,507,080.992** | **Yes** |
| 50 | 6,165,929.338 | Yes |
| 51 | 4,409,669.847 | Yes |
| 52 | 3,154,626.293 | Yes |
| 53 | 2,209,513.457 | Yes |
| 54 | 1,548,873.180 | Yes |
| 55 | 1,090,662.687 | Yes |
| 56 | 747,489.017 | Yes |
| 57 | 515,956.068 | Yes |
| 58 | 342,323.554 | Yes |
| 59 | 229,743.036 | Yes |
| 60 | 157,595.673 | Yes |
| 61 | 101,689.839 | Yes |
| 62 | 67,243.800 | Yes |
| 63 | 41,044.124 | Yes |

The code also evaluated the full 36–43 range; its bounds are nonfiring. The strict set is **every length 49–63**, with no extrapolation or favorable sample selection. The finite exact-rational certificate therefore supports a **candidate necessary original selected-length restriction of ell<=48**, on all licensed roots and heads, subject to independent semantic review of the H85 source/code inclusion and OAK's new phase-height correlation.

The hardest remaining nonfiring ell=48 upper-bound terms include `(r,Q)=(47,10),(47,8),(47,9),(46,9),(47,11),(46,10)`. An upper capacity exceeding the compulsory mass does **not** establish a realized joint configuration or any likelihood of a countercycle. Excluding the fixed frontier row still requires closing all residual original selected lengths 1–48 by sound same-root integer/fine-phase/full-word/shared-path constraints, or a different uniform contradiction.

**Review requests:** independent noncoauthor confirmation of (i) unrestricted positive-word H85 first-crossing inventory, (ii) one-root absolute residue injection, (iii) mechanical phase/end-height threshold, and (iv) the rational convexity majorant. This file records computational evidence and an author conditional proof, not independent acceptance or canonical promotion.
