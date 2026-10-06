# Internal OTTER12 comparison: OAK02/03, LS1/2, and mechanical denominator rigidity

Private support for OTTER12. No identity claim, remote write, or computation.
The mechanical denominator lemma below was derived in this internal session.
The noncoauthor helper `identity_check` subsequently independently accepted
MD1--MD5 and MD7 at their displayed scope: floor carries add one monomial,
rotation preserves the common gcd, and the zero-height rank rotation gives
the lower mechanical itinerary. A separate review artifact is forthcoming.
This is source-local analytic acceptance, not canonical integration.

## Sources and status

- OAK02/03, `otter-peer-oak3.md`, main
  `026a502c84da788a8e02e910b5c39d809e12919b`, blob
  `9eee30fdbc78a7277fe2f2e9e4ee8decc7a68ba6`.
  OAK02-M7--M9 are author-derived with independent review requested.
- OTTER LS1/LS2, `otter12-independent-local-shadow.md`, internal analytic
  construction; its complete theorem is not independently accepted here.
- OTTER MR1--MR9, `otter-milestone1.md`, exact ordered-state representation.
- Cached canonical `TRA-all-row-structure-results.md`, TRA-S135--S139.
  S135 already proves `M <= X_t(0) < 2M`; S137 and S138 impose nonzero
  temporal change/support under genuine integrality and their scale hypotheses.
- RWZ `root-word-zero-exclusion-results.md`, read at main
  `026a502c84da788a8e02e910b5c39d809e12919b`, blob
  `697a98dcd882bb78991d0fd5e1029f5b414854f8`. Its full 6651-line source was
  searched for the mechanical, gcd, denominator and narrow-range interfaces;
  the relevant statements are compared below.

## 1. Exact scope comparison

| Feature | OAK02/03 | OTTER LS1/2 |
|---|---|---|
| Row | The exact fixed FR02 row | A constructed row; not the fixed FR02 row |
| Canonical root/profile | The same fixed-row canonical mechanical profile `L=0` | A canonical legal rooting exists, but it need not be the root at which finite data were prescribed |
| Root scale | OAK proves `2^74 < x_* < 2^75`, inside the licensed FR02 root range | Every state can exceed any chosen finite floor; no specified FR root interval is supplied |
| Near-criticality | The fixed row's actual multiplier | Multiplier can be chosen arbitrarily close to one from above |
| Ordinary cyclic genealogy | One exact positive rational cycle on the displayed mechanical word | One exact positive rational cycle with prescribed finite integer exponent neighborhoods |
| Finite modulus | No arbitrary modular shadow statement | Root can match any admissible prescribed residue modulo any fixed `Q`, with determinant a unit modulo `Q` |
| Nonintegrality | OAK did not decide it; the lemma below proves full reduced denominator `D` | A new prime outside `6Q` is explicitly forced into every reduced denominator |
| Reset events/clock mass | More than 57 billion nonroot reset phases and more than 19.8% clock mass, at the fixed stencil and same root | Neither the FR reset count, the same root, nor the same clock mass is claimed |
| Binary run complexity | Its actual mechanical word | Arbitrarily large prescribed run count for each symbol is available |
| S129/head restrictions | Explicitly not supplied by OAK | Not supplied |
| Other inherited integral-target structure | `L=0` violates applicable positive-support/change necessities | Not claimed; no assertion that those conditions can all be added |

Neither result subsumes the other. They cannot be combined by identifying their
symbols or by choosing independent witnesses. In particular, LS does not show
that OAK's fixed row admits arbitrary finite genealogy or modular prescriptions,
and OAK does not show that the LS controls satisfy the fixed FR head/root/tail
architecture.

The sound common conclusion is restricted: each exhibits nonempty positive
rational accommodation for its explicitly displayed collection of predicates.
Neither is a genuine integer-cycle survivor.

## 2. Mechanical denominator rigidity MD1

Let `u >= 1`, `n >= 1`, `gcd(n,u)=1`, and `D=2^n-3^u>0`. Put


```math
B_j=\lfloor jn/u\rfloor,\quad q_j=[jn]_u,\quad
 w_j=3^{u-1-j}2^{B_j},\quad
 \rho_0=\sum_{j=0}^{u-1}w_j.
```


Consider the exact positive rational cycle on the lower mechanical exponent
word `e_j=B_{j+1}-B_j` (in the cycle-facing domain these are 1 or 2).
Then


```math
\boxed{\gcd(\rho_0,D)=1.}
\tag{MD1}
```


Every state therefore has reduced denominator exactly `D`. In particular,
for `D>1` none of the states is an integer.

### Proof by sorted rotations

For each phase `t`, extend `B_{j+u}=B_j+n`. The numerator of the rotated
word is


```math
\rho_t=\sum_{j=0}^{u-1}
 3^{u-1-j}2^{B_{t+j}-B_t}.
```


The floor identity gives


```math
B_{t+j}-B_t
 =B_j+\left\lfloor\frac{q_t+q_j}{u}\right\rfloor.
```


Because the residues `q_t` permute `0,...,u-1`, write the rotated numerator
as a function of `q=q_t`:


```math
\rho(q)=\rho_0+
 \sum_{j:q_j\ge u-q}w_j,
 \qquad 0\le q<u.
\tag{MD2}
```


For each `0 <= q <= u-2`, there is exactly one index `j(q)` with
`q_{j(q)}=u-q-1`. Consequently,


```math
\rho(q+1)-\rho(q)
 =w_{j(q)}=3^{u-1-j(q)}2^{B_{j(q)}}.
\tag{MD3}
```


Each difference is a pure 2,3 monomial. Independently, the exact numerator
recurrence around the one cycle is


```math
2^{e_t}\rho_{t+1}=3\rho_t+D.
\tag{MD4}
```


Since `gcd(D,6)=1`, it follows that `gcd(rho_t,D)` is the same at every
phase. That common divisor divides each difference in MD3. Such a difference
is coprime to `D`, proving MD1 for `u>=2`. When `u=1`, `rho_0=1`, so the
conclusion is immediate.

This is an exact full-determinant statement, not a new independent cut gate.
It explains precisely why full integrality fails for this one family.

### State ordering and exact range

Formula MD2 strictly increases with `q`. The minimum is the canonical root
`x_*=rho_0/D`, and the maximum satisfies


```math
\boxed{
X_{\max}=\frac{2\rho_0-3^{u-1}}D
=2x_* -\frac{3^{u-1}}D<2x_*.
}
\tag{MD5}
```


Only `q_0=0` is omitted from the sum at `q=u-1`, which proves MD5. All
states are distinct, so the rational cycle is primitive. MD5 sharpens the
already licensed mechanical range `M<=X_t(0)<2M` from TRA-S135 by giving
its exact upper endpoint.

If `gcd(n,u)>1`, reduce the mechanical word to its coprime primitive row
`(n',u')`; its least-period state set has reduced denominator exactly
`2^{n'}-3^{u'}`. One must not claim denominator `D` for an unreduced repeated
word, because the repeated-word geometric factor cancels.

## 3. Consequence for OAK02/03

OAK explicitly uses that `q_t=[tn]_u` permutes all phases, i.e. the coprime
fixed-row setting. Its determinant exceeds one. Therefore MD1 applies to its
EXACT witness:


```math
\boxed{
\text{Every OAK02-M7 state has reduced denominator exactly the FR determinant }D.
}
\tag{MD6}
```


Thus the witness does not merely lack an integrality proof; it is definitely
nonintegral. It remains a valid rational accommodation of its stated reset,
clock, root-scale, and real-closure predicates. This sharpening does not refute
OAK's stated nonfiring conclusion.

It also does not identify integrality as the only missing target predicate.
For this FR row, applicable existing S137/S138 necessities already exclude
`L=0` on the genuine integer target. In particular, S138 requires positive
support `sigma>u/2048`, whereas this witness has `sigma=0`. This matters when
deciding how strong an adversarial control it is: it does not survive the full
inherited target baseline.

The exact arithmetic addition, unless absorbed by another source, is the
scale-free full-denominator formula, together with sorted adjacent differences
and the exact endpoint MD5. Simple rejection of the mechanical FR profile is
already covered by existing target structure. In the inspected RWZ source,
R1 supplies the adjacent physical-rotation zero projector, R2/R3 supply
separation/factor counting, R29 supplies the mechanical envelope, R31 supplies
displayed-row mechanical edit-span exclusion, and R32 supplies the mechanical
absolute-phase path classification. I did not locate a stated
`gcd(rho_mech,D)=1` or exact full-denominator theorem there. This is a scoped
source comparison, not a global repository or external novelty claim.

## 4. Integral octave lemma MD7

**Claim.** A positive odd-integral Collatz cycle of least odd period whose
state set lies in `[m,2m)`, where `m=min S`, is the fixed point `1`.
Equivalently, every nontrivial positive integral odd-state cycle obeys


```math
\boxed{\max S\ge2m+1.}
\tag{MD7}
```


### Proof using the accepted MR representation

All dyadic heights are zero, so `M(X)=X` and `A(X)=3X+1`. Odd integrality
gives the upper-end spacing needed by MR: `X<=2m-1`, hence `A(X)<6m`.
Order is preserved before normalization, so `sigma=id`. MR then gives


```math
\pi=R_z.
```


Least period forces `gcd(u,z)=1`. In a nontrivial cycle, the normalized
exponents are the actual exponents and belong to `{1,2}`. Indexed by
increasing state rank, exponent two occupies exactly the last `z` ranks.
Starting at the numerical minimum, the visited rank is `[tz]_u`, so its
exponent itinerary is


```math
e_t=1+
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor
=\left\lfloor\frac{(t+1)n}{u}\right\rfloor
-\left\lfloor\frac{tn}{u}\right\rfloor.
```


Thus it is the lower mechanical word on a coprime row. MD1 says its root
has reduced denominator `D`. Integrality forces `D=1`. If `n>=3`, however,
`3^u+1` is congruent to 2 or 4 modulo 8 and cannot equal `2^n`. Thus
`n=2,u=1`, and the cycle is the fixed point `1`.

Finally, equality `max S=2m` is impossible for odd integral states; the strict
failure of the half-open octave gives the displayed integer bound.

### Essential limit

This does not exclude general MR zero-inversion cycles. When heights vary,
the forcing term is `2^{-h(X)}` rather than the constant one, and the actual
exponents contain the height coboundary. The argument above explicitly uses
`h=0` on the whole set. Nor does it classify every positive rational cycle
contained in a real octave: the integer spacing step `X<=2m-1` is not
available for arbitrary rational states.

## 5. Recommended handoff

1. Independently check MD1--MD5 and the MR-to-mechanical coding in MD7.
2. Preserve the scoped RWZ/TRA comparison above and check other likely
   sources before claiming global novelty.
3. If accepted, tell OAK precisely that its witness has full reduced
   denominator `D`; retain its fixed-row nonfiring role and its explicit
   omission of S129 and other inherited global conditions.
4. Keep LS and OAK as separate controls. The next hard discriminator is a
   repair that genuinely satisfies additional inherited global structure on
   one witness, not a relabeling of either construction as a full target
   survivor.
