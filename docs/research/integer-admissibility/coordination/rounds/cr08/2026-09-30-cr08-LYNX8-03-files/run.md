# LYNX8/03 — bounded exact RR62 family realization control

**Preregistered:** 2026-09-30 15:15 -07:00  
**Owner:** LYNX8, execution token `PUMA8-chat-sol-20260930T0835-0700-93AC52`, generation 0.  
**Authority:** D8/r5 standing bounded local-check permission. No paid calls, external workers, randomness, or network.

## Exact domain

One row/depth only:
[
(u,z,n,b)=(17,10,27,6),qquad
D=2^{27}-3^{17}=5{,}077{,}565,qquad G=16.
]
Then
[
Q=2^{27}G,qquad q=lfloor Q/Dfloor=422.
]
This is the reviewed RR62/C24 signature
[
P_2,qquad qequiv6pmod{16},quad qequiv14pmod{24},
quad b {m even},quad x_0equiv2pmod3.
]

Enumerate legal profiles on this single row only if they satisfy the exact
RR-R14 edge prerequisites common to the required family:

- (L_1=0, L_2=L_3=1);
- terminal (L_{16}ge1);
- the source (q+2=424) requires a first edge with (j_t(L)=5), equivalently on this row (L_4=1) or (L_5=2).

For an (R=4) candidate additionally require (L_4=L_5=2), from plus source
4 and source 424. The ambient number of edge-admitted profiles is bounded by
90,654; stop if this count is exceeded.

## Parent gates

For each edge-admitted profile compute exact ideal mass (S_+(I(L))),
exposure
[
E_L=S_+(I(L))-min_{ginoperatorname{Min}_Gamma I(L)}s_+(g),
]
and retain only:

- (m_*=lfloor E_L/Dfloor=q+R) with (R=2) or4;
- (A=lfloor(E_L-Q)/Dfloor=R);
- RR62 parent projection (P_2), checked by the exact low-binary normalized
  parent mass modulo32.

The check is an exact integer calculation. No integer root or response
attainment is assumed.

## Exact filter decoder

For every retained parent decode each required mass under that same parent:

- (R=2: D(2)+Q, D(423)-Q, D(424)-Q);
- (R=4: D(2)+Q, D(4)+Q, D(423)-Q, D(424)-Q, D(426)-Q).

Use RR-R14's exact column expansion, descending in ternary order, while
enforcing one legal child (Kle L). Under fixed (L), exact-mass uniqueness
is also independently guaranteed by LOP8/24 A3. A parent fails immediately if
any required mass has no legal filter.

## Generated lattice

If all required masses decode, freeze those unique filters and close them under
set union and intersection. Equivalently close their legal child ideals under
meet/join. Enumerate the finite generated lattice until stable.

For every generated nonempty proper upper filter compute its exact mass.
Classify:

- **GENERATED_NEUTRAL:** some generated legal filter has mass divisible by D;
- **SURVIVING_GENERATED_LATTICE:** all generated nonempty proper filters are
  nonneutral and the reviewed C7 pair/four-filter conditions hold;
- **INDIVIDUAL_SOURCE_REJECTION:** some exact required mass does not decode;
- **NO_SCALAR_PARENT:** no edge-admitted parent passes the scalar RR62 gates.

The computation does not extrapolate to any other RR62 parent/root signature.
A surviving object would be an outward legal countercarrier, not an integer
cycle. An empty result is a finite conditional boundary only unless an analytic
source obstruction is separately proved.

## Limits

Standard-library exact integers only. One row, one depth, at most 90,654
edge-admitted profiles. Hard stop at 30 seconds in the mathematical loop.
No widening or second row is authorized by this record.


## Pre-execution prior correction to control 1

Before using the registered (17,10), b=6 profile enumeration as evidence, apply
canonical RR-R21.1:
[
E_L<S_+(I(L))<rac u3,2^{n-2}.
]
Hence
[
m_*=lfloor E_L/Dfloor
<
rac{17,2^{25}}{3cdot5{,}077{,}565}
<38.
]
But the selected transition depth has (q=lfloor Q/Dfloor=422), so
(Qle E_L) is impossible on every parent. Therefore control 1 is retired as
**OLD_PRIOR_MASS_CEILING** without using its profile enumeration to support any
claim. No generated-lattice conclusion is drawn from that row.

## Follow-up preregistration — (56,33) exact tail completion

Use only
[
(u,z,n,b)=(56,33,89,2),quad G=1,quad q=6,
]
the reviewed RR62/C24 signature (P_2), even (b), (x_0equiv1pmod3),
and the (R=2) forced sources
[
P={2},qquad N={7,8}.
]

Start from the saved D7 parent in
`LYNX8/02`, but apply the reviewed RR62 (P_2) projection first:
set the exact forced low-boundary prefix
[
L_2=L_3=1,quad L_4=2,quad L_5=U_5=2.
]
Keep coordinates (0,ldots,47) fixed after that correction. Re-enumerate only
the tail (L_{48},ldots,L_{55}), with
[
0le L_tle3,
]
subject to bridge legality and (L_{56}=0). This is at most (4^8=65{,}536)
raw assignments and substantially fewer legal completions.

For each tail completion require, on the same full parent:

1. reviewed RR61 scalar branch (m_*=8, A=2);
2. reviewed RR62 parent projection (P_2), checked by normalized parent mass
   modulo32;
3. exact decoding of all three unique filter masses
   (2D+Q, 7D-Q, 8D-Q).

The exact decoder uses RR-R14's column expansion with backward ternary pruning
and child legality. If all three masses decode, close their full union/
intersection lattice and test every generated nonempty proper filter modulo D,
including the two C7 cross-sign pair conditions and OAC-R13 incomparability of
the two minus filters.

Stop at the first **SURVIVING_GENERATED_LATTICE** or **GENERATED_NEUTRAL**
certificate; otherwise report exhaustive **TAIL_FAMILY_INDIVIDUAL_REJECTION**.

Limits: one fixed prefix, eight tail coordinates, height cap three, standard
library exact integers, 20-second loop cap. No widening, second prefix, R=4
search or other RR62 signature is authorized by this record.


## Execution outcome

### Control 1

Canonical RR-R21.1 was applied before interpreting the registered profile
enumeration. It gives (m_*<38) while the selected depth has (q=422).
Outcome: **OLD_PRIOR_MASS_CEILING**. No profile-search output is used as
scientific evidence.

### Control 2

Executed the registered fixed-prefix ((56,33),b=2) tail family with exact
integer arithmetic.

```
legal tail completions:          1324
scalar + P2 compatible parents:   470
parents decoding plus source 2:     0
```

The loop completed far below the 20-second cap. Since source 2 never decodes,
the prescribed protocol stops before testing sources 7 and 8 and before any
generated-lattice closure.

Outcome: **INDIVIDUAL_SOURCE_REJECTION** for this finite carrier.

Tracked exact checker:
[code/d8_tail_family.py](code/d8_tail_family.py)

Tracked compact certificate:
[d8-tail-certificate.json](d8-tail-certificate.json)

No second prefix, R=4 family, broader row search, E3 census, paid call or
external worker was used.
