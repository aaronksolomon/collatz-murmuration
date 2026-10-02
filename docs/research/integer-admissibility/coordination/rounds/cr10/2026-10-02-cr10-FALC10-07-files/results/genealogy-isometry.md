# FALC10 F9 — ternary isometry and the absorption boundary of F8

Owner: [FALC10/07](../../2026-10-02-cr10-FALC10-07-work.md).
Created: 2026-10-02; local clock checked at 13:41:30 -0700 before drafting.
Status: **author proof; independent review pending**. This is a uniform coupling/redundancy statement on the declared exact-product carrier, not a generic cycle exclusion.
Source: [F8](fixed-root-elimination.md), initially published at `fbb893a1d32a5c821520aa04022ff4aee384e6c5`, and its pinned F5/F7/AOP/TAU comparisons.

## F9.1 — the free-block product map preserves ternary precision exactly

Retain F8's fixed first block r -> s and U,V,K,T,G, with K>0. Exact product determines the third entrance from the second:

```math
x_3=\Psi(x_2),\qquad
\Psi(X)=\frac{UC_3(A_2X+C_2)}{KX-UA_3C_2}.
\tag{F9.1}
```

Every quantity U,V,C2,C3,K is a three-adic unit. For any rational X,X' whose denominators are prime to three and whose residues modulo three are nonzero, both denominators in F9.1 are units. The exact difference identity is

```math
\Psi(X)-\Psi(X')
=-\frac{UVB_2B_3C_2C_3(X-X')}
{(KX-UA_3C_2)(KX'-UA_3C_2)}.
\tag{F9.2}
```

Consequently

```math
\boxed{v_3(\Psi(X)-\Psi(X'))=v_3(X-X').}
\tag{F9.3}
```

Equivalently, for every k>=1 the induced map on units modulo 3^k is a bijective isometry. Its inverse is

```math
X=\frac{UC_2(A_3Y+C_3)}{KY-UA_2C_3}.
\tag{F9.4}
```

The finite-residue statement does not require real positivity or a state ceiling. Positive real completions additionally require X>UA3C2/K; there the map is strictly decreasing and stays above UA2C3/K. These Archimedean gates remain separate.

**Proof.** Expand F8.9 and solve for x3 to obtain F9.1. Subtract two fractions; the determinant is -UVB2B3C2C3 because K+A2A3U=B2B3V. It is a unit modulo three, and so are both denominators, proving F9.2--F9.3. Solving for X gives F9.4, which maps units to units and proves bijectivity. No probabilistic or generic equidistribution assumption is used. QED.

## F9.2 — at a compatible root only one free incoming label remains

Fix 1<=k<u and suppose the marked root passes its prescribed cyclic incoming condition, equivalently G=0 modulo 3^k by F8.8. Set c2=s and c3=F2(s), interpreted modulo 3^k; F2(s) is allowed to be a rational with power-of-two denominator, not an asserted actual integer state.

For any F8 exact-product completion,

```math
\boxed{x_2\equiv c_2\pmod{3^k}
\quad\Longleftrightarrow\quad
x_3\equiv c_3\pmod{3^k}.}
\tag{F9.5}
```

Either side, together with the fixed root's compatibility and the retained actual internal block edges, supplies the entire all-phase incoming condition. Thus the two remaining ternary labels cannot be charged independently once exact product is retained.

**Proof.** Direct substitution gives

```math
\Psi(s)-F_2(s)
=-\frac{(A_2s+C_2)G}{B_2(B_2C_3+G)}.
\tag{F9.6}
```

When G=0 modulo 3^k, the right side vanishes modulo 3^k and its denominators are units. F9.3 therefore gives F9.5. Starting from r, the internal edges of block 1 propagate the prescribed incoming residues to s. Either free entrance label and F9.5 propagate them through blocks 2 and 3, including the final root phase. The prescribed modular orbit is unique because the row determinant is a unit modulo three. This is the same uniqueness already used in F6/F8, not a new root-existence assumption.

More precisely, if G!=0, then v3(Psi(s)-F2(s))=v3(G). If v3(x2-s)<v3(G), F9.2 and F9.6 have unequal valuations, so v3(x3-F2(s))=v3(x2-s). At the equal-valuation case cancellation may occur; no unconditional precision gain is inferred there. QED.

## F9.3 — the apparent new congruence is the ordinary block cylinder

Let m=2*3^k. Under the compatible-root hypothesis and actual odd block-2 endpoints, F8.7 is equivalent to

```math
\boxed{Kx_2\equiv UT\pmod{B_2m}.}
\tag{F9.7}
```

Its binary part is just the exact block-2 cylinder modulo 2B2; its ternary part is x2=s modulo 3^k. In particular this is an absorption result for a proposed extra congruence, not a new modulus to multiply into the old cylinder.

**Proof.** The root condition gives UT=K s modulo 3^k, and K is a unit. For the binary part, use A2*x2+C2=B2*y2:

```math
Kx_2-UT
=B_2(B_3Vx_2-UA_3y_2-UC_3).
```

The bracket is even: its first term is even and its last two terms are odd. Conversely, K=-A2*A3*U modulo 2B2 and the odd units cancel, so F9.7 modulo 2B2 gives A2*x2+C2=B2 modulo 2B2, exactly the odd-endpoint cylinder. CRT proves the claim. QED.

## F9.4 — a sound short-window seam criterion, with its prior dependence exposed

Let

```math
x_2^0=UT/K.
```

Suppose every completion surviving the licensed, blockwise-intersected common-root windows has

```math
|x_2-x_2^0|<B_2m/K.
\tag{F9.8}
```

Then F9.7 forces x2=x2^0. Equivalently F8's divisor ratio t equals one, so the middle seam y2=x3 closes. A positive integer completion then requires K|T, with v0=T/K, and is reduced to

```math
x_2=v_0U,\quad y_3=v_0V,\quad x_3=F_2(x_2).
\tag{F9.9}
```

The remaining genealogy is v0=v modulo m. All prescribed seams close exactly when v0=v. If U=V=1, the first and merged remaining blocks can instead close individually; least-period/no-proper-block-closure hypotheses must still be enforced where claimed. For U!=V and v0!=v, the selected successor multiset is not closed.

**Proof.** F9.7 makes K*x2-UT an integer multiple of B2*m; the strict bound forces zero. F8.10 then gives t=1 and the middle seam. Product gives y3=(V/U)x2. Since gcd(U,V)=1, both endpoints being integral force v0 integral; equivalently K divides T. The last assertions are exactly F6 applied after merging blocks 2 and 3. QED.

This criterion is uniform in nonroot state magnitude under its explicit window hypothesis. It does not prove that an actual cycle's windows meet that hypothesis. It combines an existing exact cylinder, the product curve and the already retained windows. The small inequality is not an independent arithmetic cost or a new full-prior rejection theorem.

## Exact algebraic control separating root-only and all-phase tests

Reorder the previously read ORCA/PUMA static control into its three actual connected blocks:

```math
155 -> 233 -> 175,\qquad
385 -> 289 -> 217,\qquad
7 -> 11.
```

The block gaps are (0,1), (1,1), (0), so the row is (n,u,z)=(8,5,3). At the marked entrance r=155, s=175:

```math
v=5,\ U=35,\ V=31,\ K=47,\ T=37,\ G=198,
```

```math
(a,b,c,d,e,f)=(5,7,31,1,1,11),\qquad (v_2,v_3)=(7,1).
```

At k=2 the root condition holds because 18 divides G. But v2*c-v3*b=210 is not divisible by 18, so all-phase incoming depth two fails. The exact product is unchanged by this connected reordering, and sources and successors are each distinct. This is a literal algebraic separation of a root check from the joint condition, not a full-prior carrier.

The marked entrance 155 here is not the canonical root of the rotated legal profile. The canonical root, basin, common-root CBR ceilings and stronger excursion conditions are not claimed passed. The control is used only for the precisely stated positive-integer cut-block algebra. No new search or finite execution is asserted by this hand derivation; a separately preregistered replay follows.

## Changed research picture and handoff

F8 removes free cross-gcd variables at a fixed root, but its ternary side does not accumulate two independent costs. F9 proves a scale-uniform isometry: exact product transports, rather than amplifies, the remaining ternary precision. F9.7 explicitly identifies the attempted additional congruence with the inherited exact block cylinder.

This does not rule out useful Archimedean thinning, prime-factor/divisor exclusions, or a zero-sensitive source of connected packets. It rules out only the extra independent-ternary-cost interpretation on this specified fixed-root, two-free-block product relation. For generic exclusion, the still-missing connector is a compulsory actual packet plus licensed windows/arithmetic that reject its exact divisor alternatives without assuming almost the full orbit or the desired seams.

PUMA10/WOLF10/BISON10 or a non-coauthor: independently review F9's determinant, inverse, root-compatibility equivalence, binary-cylinder absorption and the strict window boundary. No acceptance of adjacent F6/F7/F8 claims is inferred from a review of this file alone.
