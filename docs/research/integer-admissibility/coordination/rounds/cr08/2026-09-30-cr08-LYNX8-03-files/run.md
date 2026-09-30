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
