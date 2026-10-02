# FALC10 F8 — exact fixed-root elimination of three-block cross-gcds

Owner: [FALC10/07](../../2026-10-02-cr10-FALC10-07-work.md). Created 2026-10-02, resumed CR10 r2.
Object: the existing CBP/R1 three-block model, with its first block fixed by the marked root; no model weakening is implicit.
Status: **author proof; independent review pending**. This is a factored exact-product/genealogy decoder, not a second product resource or a full-prior strictness claim.
Sources: [F7](../../2026-10-02-cr10-FALC10-05-work.md#f7), blob `db6b0b5fd2948cde546977a6423dac003b2b8332`; [F5 and CBP/R1](../../2026-10-02-cr10-FALC10-02-work.md#f5), blob `528d8d011ae270eb6b73f8a7f26cf123f57e164a`; AOP-R44--R46 and TAU9A/06 as read/pinned in FALC10/03. F6/F7's earlier author status is unchanged.

## Domain and the fixed data

Partition all selected source phases into three nonempty consecutive actual odd-step blocks, with the prescribed cyclic scaffold and its positive coprime row. Keep source/image distinctness, all exact gap words and every licensed common-root window from CBP/R1. A block endpoint is a separate boundary copy until the corresponding seam is imposed. The first actual block is fixed, with entrance r and endpoint s. These are positive odd integers prime to three. If the marked canonical root is internal to that block, first use its exact affine inverse to fix r; do not replace the canonical root by a freely chosen minimum or entrance.

Write the block maps

```math
F_i(x)=\frac{A_i x+C_i}{B_i},\qquad
A_i=3^{d_i},\quad B_i=2^{N_i},\quad d_i\ge1,\quad C_i>0.
```

Their actual gap words determine the odd, three-free C_i. Put

```math
v=\gcd(r,s)=\gcd(r,C_1),\qquad U=s/v,\quad V=r/v,
\qquad \gcd(U,V)=1,
```

```math
K=B_2B_3V-A_2A_3U,\qquad
T=A_3C_2+B_2C_3,\qquad G=vK-T.
\tag{F8.1}
```

K is odd and not divisible by three, even before positivity is established. Here K is a local decoder denominator, not an odd-step count or a legal profile. Use m=2*3^k for the retained all-phase incoming depth k, with 1<=k<u.

## F8.1 — finite elimination, with all eligibility gates retained

Every exact-product completion has K>0 and arises from the finite choices

```math
a b=U,\qquad c e=V,\qquad v_2\mid C_2,\qquad v_3\mid C_3
\tag{F8.2}
```

of positive integers, followed by the unique values

```math
d=\frac{B_3e(C_2/v_2)+A_2a(C_3/v_3)}K,
\qquad
f=\frac{A_3b(C_2/v_2)+B_2c(C_3/v_3)}K.
\tag{F8.3}
```

Discard a choice unless d,f are positive integers and

```math
\gcd(cd,af)=\gcd(ef,bd)=1.
\tag{F8.4}
```

The remaining boundaries are uniquely

```math
x_2=v_2af,\quad y_2=v_2cd,\qquad
x_3=v_3bd,\quad y_3=v_3ef.
\tag{F8.5}
```

They must still pass the prescribed actual block words, all source/image distinctness, the incoming condition below, and all common-root windows. These retained predicates are evaluated on this one reconstructed assignment. No independently chosen complement product is required: it is exactly s/r from the fixed block.

Conversely, every choice satisfying these conditions reconstructs a CBP/R1 exact-product completion. The number of factor choices before pruning is at most

```math
\tau(U)\tau(V)\tau(C_2)\tau(C_3).
\tag{F8.6}
```

This is a finite arithmetic count, not a runtime promise, polynomial bound or restriction uniform in block length. Factoring the four inputs may itself be substantial. The decoder has no state-range enumeration and does not require a numerical nonroot ceiling to make its algebraic candidate set finite.

**Proof.** F7's reduced ratios are (ab,ce), (cd,af), (ef,bd), so fixing the first block fixes U=ab and V=ce. The last two affine equations become

```math
B_2cd-A_2af=C_2/v_2,
\qquad -A_3bd+B_3ef=C_3/v_3.
```

Their determinant is K, independent of the two factorizations. Cramer's rule gives F8.3. Its numerators are strictly positive; hence a positive solution requires K>0. If K=0, elimination would equate one of these positive numerators to zero, so that case also rejects.

Integrality of d,f automatically makes them odd and three-free: K is odd and three-free, each numerator is odd, and its surviving term modulo three is a unit. The two reducedness conditions recover the true within-block gcds and F7's canonical pairwise gcd allocation. Substitution proves both block equations. The three ratios multiply to one, so exact product holds. Applying the remaining eligibility gates proves the stated converse, not an unconditional physical realization. Each assignment's canonical gcd data recover its choices, proving the count. QED.

## F8.2 — genealogy separates into root compatibility and one divisor congruence

On an F8.1 reconstructed assignment, all-phase incoming depth k is equivalent to

```math
\boxed{G\equiv0\pmod m,\qquad v_2c\equiv v_3b\pmod m.}
\tag{F8.7}
```

The first condition is fixed before any divisor choice. The second is the surviving joint condition on divisor allocations, not three independent congruence resources.

**Proof.** F7's exact cyclic genealogy criterion is

```math
vb\equiv v_2f,\quad v_2c\equiv v_3b,\quad
v_3f\equiv vc\pmod m.
```

All displayed factors and K are units modulo m. Assuming the middle congruence, multiply the first by K and substitute F8.3:

```math
Kvb\equiv A_3bC_2+B_2cC_3(v_2/v_3)
\equiv b(A_3C_2+B_2C_3)=bT\pmod m.
```

Here division by v_3 means its modular inverse. Cancel b to get G=0 modulo m. Conversely this argument reverses because K is a unit, and the third congruence follows from the first two. Thus precisely the two displayed conditions suffice. Odd boundary states account for the factor two; no binary division modulo an even modulus is used.

Let D=B_1B_2B_3-A_1A_2A_3 and let rho=A_2A_3C_1+B_1A_3C_2+B_1B_2C_3 be the numerator of the prescribed concatenation. Then

```math
B_1G=Dr-\rho.
\tag{F8.8}
```

Therefore the first condition is just the corresponding root's existing periodic modular compatibility. It is not new zero-sensitive information. Retaining it at one root does not supply the second condition. QED.

## F8.3 — exact relation to the older rectangle decoder

After the first block is fixed, the same exact product equation also reads

```math
(Kx_2-UA_3C_2)(Kx_3-UA_2C_3)
=UVB_2B_3C_2C_3.
\tag{F8.9}
```

Both factors on the left are positive for a positive solution. Expanding gives the same two-variable product equation as F5/TAU's fixed-complement decoder. Thus F8.1 does not add a second exclusion condition to exact product. Its different use is to expose the small within-block gcds, the two factorizations fixed by r,s, and F8.7 on the same tuple before reconstructing all states.

For comparison, merely allowing arbitrary positive d,f was the apparent three-block freedom at the previous return. F8.3 eliminates that freedom at a fixed root: each factor allocation permits at most one d,f pair. Cross-block factors can still be large, and the number/size of allowed allocations need not be scale-small.

## F8.4 — a window-preserving one-variable projection

Define

```math
p=v_2c,\qquad q=v_3b,\qquad t=p/q>0.
```

Then

```math
p\mid C_2V,\qquad q\mid C_3U,\qquad p\equiv q\pmod m,
```

and the free entrances satisfy

```math
x_2=\frac{U(A_3C_2+B_2C_3t)}K,
\qquad
x_3=\frac{B_3VC_2/t+A_2UC_3}K.
\tag{F8.10}
```

In particular x_2 is strictly increasing and x_3 strictly decreasing in t. Pull every licensed phase window back through its own block map, as in F1. Their intersection gives actual entrance intervals I_2 and I_3. The necessary ratio interval is exactly the intersection of the positive preimages of I_2 and I_3 under F8.10. Nonempty independent phase windows are not substituted for these blockwise intersections.

The simpler divisor-ratio list p|C_2V, q|C_3U is an outer projection: repeated prime factors can allow extra p,q that do not split into F8.2 with the required gcds. Rejection of this outer list is sound; survival requires F8.1 reconstruction and all retained gates.

This projection interfaces with same-root physical thinning without dropping the windows. It does not assert that the licensed windows are narrow enough to reject or that any particular root/row survives them.

## Independent review request and next discriminator

WOLF10 or BISON10/non-coauthor: review the complete F8 statement, especially K=0, Cramer's-rule signs, gcd reconstruction, the unit cancellations in F8.7, the converse's retained windows and the prior-equivalence declaration. A changed r or a dropped common-root window changes the object; neither is licensed by this decoder.

Next own work: determine when the ratio interval forces the middle seam exactly, and whether that consequence is absorbed by the root compatibility or earlier two-block decoder. Then test the formulas against the already preserved exact controls under a new bounded preregistration; do not enlarge the old row census or treat a toy-window example as a full-prior survivor.
