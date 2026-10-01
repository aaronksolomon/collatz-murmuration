# VLT9A/04 bounded audit — K9-F3.24 B11 common-parent projection

Status before execution: **preregistered, unrun**.

Purpose: independently test the earliest F4/r4 inclusion gate for the exact
K9-F3.24 scale-valid staircase packet, without widening K-depth or claiming
full-mass realization.

## Frozen domain

- K=11 universal low geometry used in KITE9/04.
- Exact q30 R2 B6 parent projection P1+i.
- K9-F3.24 only: a=4, d=5, r0=2, (ell1,ell2)=(9,7), q=158.
- Exact B11 principal-core projection:
  {(3,5,8),(3,6,9),(3,7,10),(4,5,9),(4,6,10)}.
- Require one B11 parent down-set whose principal cone at (4,5,9) equals
  exactly that staircase projection.
- Require on that same parent one plus filter with B6 projection
  {c1,c2,g,i} and normalized mass 2 mod 2048.
- Require one N2 filter with B6 projection {i} (because q=158=30 mod64)
  and normalized mass q+2=160 mod 2048.
- Direct D2.1 normalized weights and down-set/upper-filter complements only.
- This deliberately omits full masses, cells A>=11, F4-C16 residual-spectrum
  equality over the full ideal, F4-C20 parent zero, and actual returns.

## Intended evidence

A survivor is an outward common-parent projection control only. Zero survivors
would reject K9-F3.24 before full realization. A survivor means F4 must proceed
to the full residual-spectrum/parent-zero gates; it is not a cycle witness.

## Limits / environment / command

- Python standard library only.
- At most the finite threshold-parent enumeration already used by KITE
  (well below 200 parents), all finite child ideals of those parents, and at
  most 20 stored survivor pairs.
- No K12, no network/dependencies/paid service/E1/E2, no automatic widening.
- Environment: local Python tool supplied by this ChatGPT session.
- Command-equivalent evidence source:
  `python check_f324_b11_realization.py`.
- Code path: `2026-10-01-cr09-VLT9A-04-files/code/check_f324_b11_realization.py`.

Outcome will be appended after execution.


## Completed run — 2026-10-01 07:53 -0700

Execution stayed inside the preregistered domain. The published checker was run
without network, dependency installation, K12 expansion, E1/E2, paid service,
or model dispatch.

Terminal result:

[
q=158,qquad q+2equiv160pmod{2048},
]
[
oxed{	ext{parents whose principal cone equals the exact F3.24 B11 core}=2,}
]
[
oxed{	ext{common-parent }(F_2^+,N_2)	ext{ survivor pairs}=0.}
]

The two exact-core parents diagnose the failure as follows.

### Parent 1

Cells:
[
{(1,-1,0),(1,0,1),(1,1,2),
(2,1,3),(2,2,4),(2,3,5),
(3,3,6),(3,4,7),(3,5,8),(3,6,9),(3,7,10),
(4,4,8),(4,5,9),(4,6,10)}.
]

Among upper filters containing the exact staircase core and having the required
plus B6 pin, the possible normalized residues mod 2048 are
[
{1410,1602,1666,1858,1986},
]
so the required plus residue (2) is absent.

For the N2 B6 pin, the possible residues are
[
{32,160,1632,1824,1888};
]
the required residue (160=q+2) is attained once, by
[
{(2,3,5),(3,5,8),(3,6,9),(3,7,10),(4,5,9),(4,6,10)}.
]

Thus Parent 1 fails solely on the exact plus source at K11.

### Parent 2

Parent 1 plus the cell ((2,4,6)).

The plus-pin residues are
[
{1346,1538,1602,1794,1922},
]
again omitting (2).

The N2-pin residues are
[
{96,1568,1760,1824,2016},
]
also omitting (160).

Thus Parent 2 fails on both source filters.

### Interpretation

Every cell with binary layer (Age11) has normalized mass divisible by
(2^{11}=2048). Therefore no higher parent truncation or full extension can
change these residues. The exact K9-F3.24 staircase packet is not merely
unverified at common-parent level: it is **excluded** by same-parent K11
source-filter realization.

This is an independent audit of the exact staircase projection, not a replay
of KITE's generator-only K11 check. The latter deliberately allowed shorter
principal cones at the same generator position and therefore did not test the
F3.24 staircase.

Run disposition: completed; no widening.


## Second preregistration — d5 r0=2 B11 staircase-shape realization map

Status before execution: **preregistered, unrun**.

Purpose: generalize F4-C22 at the same K11 depth so F3 can select a
nonduplicative next mass-feasible tuple without testing staircase shapes that
are already common-parent impossible.

Frozen domain:

- Same universal K11 geometry and q30 R2 B6 parent/source pins as the first
  VLT9A/04 run.
- Principal generator fixed at (a,d)=(4,5); r0=2 only.
- Exact d5 B11 staircase core is determined by
  (m_4=min(ell_1,2)) cells on the a=4 chain and
  (m_3=min(ell_2,3)) cells on the a=3 chain, with
  (ell_1geell_2ge1).
- Enumerate the four distinct B11 staircase shapes:
  (m4,m3)=(1,1),(2,1),(2,2),(2,3).
- For each shape enumerate every B11 parent down-set whose principal cone is
  exactly that shape, every legal source-filter complement containing the
  core with the accepted B6 pins, and every q mod2048 with q=30 mod32.
- Report q residues for which both F2+ (target 2 mod2048) and N2
  (target q+2 mod2048) coexist on one parent.
- No staircase mass/row search, no beta/root filtering, no full masses,
  no cells A>=11, no parent-zero, no actual returns, no K12.

Limits: the same finite threshold-parent/child enumeration as the completed
first audit; at most 64 q residues, four shapes, <200 parent candidates per
shape, and no more than 20 stored witness parents per shape/q. Standard
library only; no network/dependencies/E1/E2/paid service/automatic widening.

Intended evidence: a zero q-set excludes that exact B11 staircase shape for
all full extensions at that q class. A nonzero q-set is an outward
common-parent projection control only.

Code path:
`2026-10-01-cr09-VLT9A-04-files/code/classify_d5_b11_shapes.py`.


## Second completed run — 2026-10-01 07:57 -0700

Execution stayed inside the second preregistration: K11 only, d=5, r0=2,
all four exact B11 staircase shapes, and all q mod2048 with q=30 mod32.

Write a shape as (m4,m3), where
[
m_4=min(ell_1,2),qquad m_3=min(ell_2,3).
]
The complete result is:

| B11 shape | exact-core parents | q residues mod2048 admitting both source filters |
|---|---:|---|
| (1,1) | 2 | 30, 222, 286, 478, 606, 1342, 1598, 1726, 1790 |
| (2,1) | 2 | none |
| (2,2) | 2 | none |
| (2,3) | 2 | none |

Each listed q residue already satisfies q=30 mod32. A nonempty entry is only
an outward common-parent projection control; no full mass or parent-zero claim
is made.

Because ell1>=ell2>=1, shape (1,1) means literally
[
(ell_1,ell_2)=(1,1).
]
Its exact staircase mass is
[
rac{S_+(H)}{3^u}
=
rac{1024}{6561}
left[rac12left(1-rac23ight)
+rac14left(1-rac23ight)ight]
=
rac{256}{6561}
<
rac{513}{6561}
=
rac{19}{243}
<
rac D{3^u}.
]
Thus the only K11-realizable r0=2 shape is mass-infeasible as a first
crossing. The other three shapes are common-parent impossible for every q30
binary class.

Run disposition: completed; no widening beyond the preregistered r0=2 map.


## Third preregistration — d5 r0=3 B11 staircase-shape realization map

Status before execution: **preregistered, unrun**.

Purpose: audit the only d=5 starting height left after F4-C23, at the same
K11 common-parent gate.

Frozen domain:

- Same universal K11 geometry, q30 R2 B6 parent and source-filter pins.
- a=4, d=5, r0=3.
- Staircase lengths (ell_1geell_2geell_3ge1).
- B11 shape is determined by
  (m_4=min(ell_1,2)),
  (m_3=min(ell_2,3)),
  (m_2=min(ell_3,4)).
- Enumerate all distinct clipped triples allowed by monotonicity:
  (1,1,1),(2,1,1),(2,2,1),(2,3,1),
  (2,2,2),(2,3,2),(2,3,3),(2,3,4).
- For each exact principal cone, enumerate every B11 parent down-set,
  every legal F2+/N2 source-filter complement containing the core, and
  all q mod2048 with q=30 mod32.
- No exact staircase mass/row search, no beta/root filtering, no A>=11,
  no parent-zero/returns, no K12.

Limits: same finite threshold enumeration as prior audits; 8 shapes, 64 q
classes, <200 parent candidates each; standard library only; no network,
dependencies, paid service, E1/E2 or widening.

Intended evidence: zero q-set is a uniform common-parent rejection for that
B11 shape. Nonzero q-set is only an outward projection control.

Code path:
`2026-10-01-cr09-VLT9A-04-files/code/classify_d5_r03_b11_shapes.py`.


## Third completed run — 2026-10-01 08:00 -0700

Execution stayed inside the third preregistration: K11 only, d=5, r0=3,
the eight possible clipped staircase shapes, and all q mod2048 with
q=30 mod32.

The complete common-parent result is:

| B11 shape (m4,m3,m2) | exact-core parents | q residues mod2048 admitting both source filters |
|---|---:|---|
| (1,1,1) | 1 | none |
| (2,1,1) | 1 | 94, 222, 958, 1214, 1342, 1406, 1694, 1886, 1950 |
| (2,2,1) | 1 | none |
| (2,3,1) | 1 | none |
| (2,2,2) | 1 | none |
| (2,3,2) | 1 | none |
| (2,3,3) | 1 | none |
| (2,3,4) | 1 | none |

Thus a d5/r0=3 common-parent projection requires
[
(m_4,m_3,m_2)=(2,1,1).
]
Because (ell_1geell_2geell_3ge1), this means
[
ell_2=ell_3=1,qquad ell_1ge2.
]

The exact d5/r0=3 staircase mass on this shape is
[
rac{S_+(H)}{3^u}
=
rac{1024}{6561}
left[
rac12left(1-(2/3)^{ell_1}ight)
+rac1{12}+rac1{24}
ight]
=
rac{1024}{6561}
left[
rac58-rac12(2/3)^{ell_1}
ight].
]
Using (D/3^u>19/243=513/6561), first crossing requires
[
1024left[rac58-rac12(2/3)^{ell_1}ight]>513,
]
which fails for (ell_1le3) and holds against this floor first at
(ell_1=4). Therefore any surviving d5/r0=3 staircase must have
[
ell_1ge4,qquadell_2=ell_3=1
]
and q mod2048 in the nine listed classes.

Run disposition: completed; no widening.


## Fourth preregistration — d6 r0=3 B11 staircase-shape realization map

Status before execution: **preregistered, unrun**.

Purpose: audit the only d=6 starting height left by K9-F3.23.

Frozen domain:

- Same K11 geometry and q30 R2 B6 parent/source pins.
- a=4,d=6,r0=3, generator (4,6,10).
- Lengths ell1>=ell2>=ell3>=1.
- B11 sees one a=4 cell, up to two a=3 cells, and up to three a=2 cells:
  shapes (1,1,1),(1,2,1),(1,2,2),(1,2,3).
- Enumerate exact principal-cone parents, source filters, and all q mod2048
  with q=30 mod32.
- No row/mass search, no A>=11, no parent-zero/returns, no K12.

Limits/evidence conventions identical to the prior VLT9A/04 K11 audits.
Code:
`2026-10-01-cr09-VLT9A-04-files/code/classify_d6_r03_b11_shapes.py`.


## Fourth completed run — 2026-10-01 08:03 -0700

Execution stayed inside the d6/r0=3 K11 preregistration.

| B11 shape (m4,m3,m2) | exact-core parents | q residues mod2048 admitting both source filters |
|---|---:|---|
| (1,1,1) | 1 | none |
| (1,2,1) | 1 | none |
| (1,2,2) | 1 | none |
| (1,2,3) | 1 | 222, 446, 574, 638, 702, 766, 958, 1086, 1150, 1182, 1342, 1374, 1406, 1438, 1502, 1630, 1694, 1886, 2014 |

Since for d=6 the clipped counts are
[
m_4=1,qquad m_3=min(ell_2,2),qquad m_2=min(ell_3,3),
]
the only common-parent-realizable shape requires
[
ell_3ge3,qquad ell_2geell_3ge3,qquad
ell_1geell_2.
]
All shorter d6 staircase shapes are rejected uniformly for every q30 binary
class at K11.

Run disposition: completed; no widening.


## Fifth preregistration — complete d4 B11 staircase-shape realization atlas

Status before execution: **preregistered, unrun**.

Purpose: complete the F4 K11 common-parent audit for the remaining a=4,d=4
branch across r0=1,2,3.

Frozen domain:

- Same K11 geometry and q30 R2 B6 parent/source pins.
- Generator (a,d)=(4,4), A=8.
- For r0=1,2,3, enumerate every distinct clipped B11 staircase shape induced
  by monotone lengths ell1>=ell2>=ell3>=1, with visible capacities:
  a4 up to 3 cells, a3 up to 4 cells, a2 up to 5 cells.
- Enumerate every exact principal-cone parent, legal F2+/N2 source filters
  containing it, and all q mod2048 with q=30 mod32.
- No staircase mass/row/plateau search, no beta/root filtering, no A>=11,
  no parent-zero/returns, no K12.

Limits: finite threshold enumeration only, generated clipped shapes only,
64 q classes, <200 parent candidates per shape; standard library, no network,
dependencies, paid service, E1/E2 or widening.

Code:
`2026-10-01-cr09-VLT9A-04-files/code/classify_d4_b11_shapes.py`.


## Fifth completed run — 2026-10-01 08:06 -0700

Execution stayed inside the complete d4 K11 atlas preregistration.

Twenty-five distinct clipped staircase shapes occur across r0=1,2,3.
Exactly one admits a common-parent realization with both source filters:

[
oxed{(r_0,m_4,m_3,m_2)=(3,2,2,1).}
]

Its compatible q classes modulo 2048 are exactly
[
oxed{qequiv30, 222, 1342pmod{2048}.}
]

Every other d4 clipped staircase shape has zero q30 common-parent realization
at K11.

Because
[
m_4=min(ell_1,3)=2,quad
m_3=min(ell_2,4)=2,quad
m_2=min(ell_3,5)=1
]
and (ell_1geell_2geell_3ge1), the unique shape means literally
[
oxed{(ell_1,ell_2,ell_3)=(2,2,1).}
]

Its exact staircase mass is
[
rac{S_+(H)}{3^u}
=
rac{512}{2187}
left[
rac12left(1-(2/3)^2ight)
+rac14left(1-(2/3)^2ight)
+rac18left(1-rac23ight)
ight]
=
rac{704}{6561}.
]
The generator weight is (256/6561), so the first-crossing window is
[
rac{448}{6561}<delta<rac{704}{6561}.
]

Unique B11 parent:
[
{(1,-1,0),(1,0,1),(1,1,2),
(2,1,3),(2,2,4),(2,3,5),(2,4,6),
(3,3,6),(3,4,7),(3,5,8),
(4,4,8),(4,5,9)}.
]

Exact principal core:
[
{(2,4,6),(3,4,7),(3,5,8),(4,4,8),(4,5,9)}.
]

The plus filter is unique at K11:
[
{c_1,c_2,g,i,(2,4,6),(3,4,7),(3,5,8),(4,4,8),(4,5,9)}.
]

For q=30,222,1342 the compatible N2 filters are respectively:
[
egin{aligned}
q=30:&quad
{i,(2,4,6),(3,3,6),(3,4,7),(3,5,8),(4,4,8),(4,5,9)},\
q=222:&quad
{i,(2,4,6),(3,4,7),(3,5,8),(4,4,8),(4,5,9)},\
q=1342:&quad
{(2,4,6),(3,4,7),(3,5,8),(4,4,8),(4,5,9)}.
end{aligned}
]

Run disposition: completed; no widening.
