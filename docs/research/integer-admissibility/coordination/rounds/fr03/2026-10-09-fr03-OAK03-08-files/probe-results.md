# OAK03/08 — certified rational eighth-grid PH85 result

- **Date:** 2026-10-09 America/Los_Angeles; researcher OAK03 under same immutable claim.
- **Prerecorded and source-preserved before execution:** [run.md](run.md), [probe.py](probe.py).
- **Actual execution:** `python3 /mnt/data/oak03_08_probe.py` with Python 3.13.5, stdlib only; git blob SHA-1 `0259e64d530e7c6a1961885bb2b4819140e7a49b` identical to GitHub published source; source SHA-256 `a176bf91d27507f8b07712495f7cc9265c171afbbae5168ffbf268d9bc21d4de`. Bounded exact sums only, no orbit search and no network.
- **Mathematical status:** numerically **proved exact rational majorant**, conditional as a genuine ARR length exclusion on semantic acceptance of original global H85 stopped-code source injection and population transfer. Independent noncoauthor mathematical audit required for OAK03 phase bound itself; no fixed-row cycle exclusion.
- **Checks:** `NODE_INTEGER_CERTS_PASS`, `GCW_AND_PH85_PEER_REGRESSIONS_PASS`; all 28 lengths 36–63 tested exactly; no assertion failures.

## Certified node bounds and same-source projection

Nodes (a=j/8), upper rational ordinates (b_j/10^6), (j=0,ldots,8):

[
(b_0,ldots,b_8)=(1000000,917005,840897,771106,707107,648420,594604,545254,500000).
]

For 1<=j<=7, the script checks `2**j * b_j**8 > 10**48` in exact **integer** arithmetic; this is (b_j/10^6>2^{-j/8}). Endpoints are equal at 0 and 1. Convexity of (amapsto2^{-a}) gives a rational **piecewise-linear upper bound** (Phi_8(a)) on every (ain[0,1]). For the same actual source of phase (q_s), high mechanical count and endpoint height as OAK03-PH85.3, define
[
widehat g_8(r,ell,Q)=
egin{cases}
1,& h_-=max(0,ell+Q-lfloor(r+ell)z/ufloor)=0,\
2^{-(h_--1)}Phi_8(1-{(r+ell)z/u}),& h_-ge1.
end{cases}
]
This **replaces** the previous single-chord ((1+f)/2) majorant, not adding another weighted resource. The program checks each term against the old and new bound and all retained source-specific (r,Q) cone classes.

The candidate same-selected mass upper envelope, using accepted R6 N and BIRCH's absolute H85 code-to-source inclusion, is
[
widehat B_ell^{mathrm{PH8}}
=sum_{r=lceil(2ell-29)/3ceil}^{47}
sum_{Q=0}^{lfloor(3r+29-2ell)/5floor}
N(85-r,Q),widehat g_8(r,ell,Q).
]
This keeps **one actual ((r,Q,h,q_s)) per source** and actual source weights, without multiplying independently chosen code/phase populations.

## Exact decisive rational values

Compulsory original ARR selected weight:
[
W(mathcal A_ell)>rac{145893750}{17}=8,581,985.294117ldots
]

**First strict length is 49:**
[
oxed{
widehat B_{49}^{mathrm{PH8}}
=rac{18719395521754171500531593}{2200448724992000000}
=8,507,080.99177ldots
}
]
with exact positive margin
[
oxed{
rac{145893750}{17}-widehat B_{49}^{mathrm{PH8}}
=rac{2801992301980684490962919}{37407628324864000000}>0.
}
]

The last nonfiring length is 48:
[
widehat B_{48}^{mathrm{PH8}}
=rac{3681258732225115678242749}{314349817856000000}
=11,710,707.38114ldots
>rac{145893750}{17}.
]

The exact old, coarse, quarter and eighth envelope regressions at ell49 are
[
egin{array}{rl}
B_{49}^{m GCW}&=190107935/16,\
B_{49}^{m coarse}&=310222905860619348559/35207179599872,\
B_{49}^{m quarter}&=37507964754997283511946203/4400897449984000000,\
B_{49}^{m eighth}&=18719395521754171500531593/2200448724992000000.
end{array}
]
No floating point values determine any strict inequality.

| Selected (ell) | Rational eighth-grid bound (decimal display) | Strictly under mass? |
|---:|---:|:---:|
| 44 | 39,372,384.203 | no |
| 45 | 29,392,760.946 | no |
| 46 | 21,744,042.238 | no |
| 47 | 16,066,306.427 | no |
| 48 | 11,710,707.381 | no |
| 49 | **8,507,080.992** | **yes** |
| 50 | 6,165,929.338 | yes |
| 51 | 4,409,669.847 | yes |
| 52 | 3,154,626.293 | yes |
| 53 | 2,209,513.457 | yes |
| 54 | 1,548,873.180 | yes |
| 55 | 1,090,662.687 | yes |
| 56 | 747,489.017 | yes |
| 57 | 515,956.068 | yes |
| 58 | 342,323.554 | yes |
| 59 | 229,743.036 | yes |
| 60 | 157,595.673 | yes |
| 61 | 101,689.839 | yes |
| 62 | 67,243.800 | yes |
| 63 | 41,044.124 | yes |

For ell36–43 the same script reports nonfiring bounds; ell36 is 341,366,301.845 and ell43 is 52,550,445.051. All 28 source strata were evaluated and ordered. This is a deterministic finite certificate, not an empirical law.

## Scientific disposition, falsifiers and exact next test

**New candidate necessary length restriction, conditional on source/code semantic audit:**
[
oxed{ell_*le48qquad	ext{on the genuine fixed-row compulsory ARR-selected population}.}
]
It strengthens [BIRCH03 GCW85-r1](../../2026-10-09-fr03-BIRCH03-12-work.md)'s conditional (ell_*le49) **by one length**, using an exact same-source mechanical phase / endpoint height / canonical-weight correlation. This is a *single joint capacity* proof; the improvement is not another marginal inventory or independent charge.

The dominant ell48 **nonfiring** strata remain around (r,Q)=(47,10),(47,8),(47,9),(46,9),(47,11),(46,10), all requiring still-unattached source-to-fine-phase, complete word and reset genealogy on the original selected packet. Nonfiring does not construct a single source, much less a cycle. Genuine fixed-row exclusion needs the (ell_*le48) branch to be handled on all licensed roots/heads, or a different global incompatibility. A source-residue coding error or illicit absolute transfer would invalidate both BIRCH GCW and this sharpened consequence; independent semantic review is the decisive next step.

**Proof request:** noncoauthor reviewer to audit the source-to-absolute H85 congruence, unrestricted positive exponent stopped-code N inventory, actual h+C−(ell+Q) endpoint, exact source-phase threshold (q/uge1-f), and piecewise rational convexity inequality. The code checks arithmetic only.
