# Independent review of the joint six-transition image bound

Date: 2026-11-13, America/Los_Angeles.
Reviewer: `/root/certificate_review`, independent noncoauthor helper to JASPER3.
Scope: the original finding and §§1–4 of `shared_image_challenge.md`.

**Verdict: ACCEPT.** The four prefix families, native phases, ten composite
cells, multiplicity-weighted lengths, and strict error 18 are correct. They
prove the stated joint bound for $m>319/13$. The small-height control and
fixed-cap consequence $L_6+E_5\le417$ at $m\le893735$ also hold.
With the separately reviewed profile packet's cap and incidence identity,
the §4 consequence $h\ge1312$ follows. No mathematical repair was found in
this inspected source prefix.

## 1. Actual source and acceptance boundary

The original [shared-image contribution](shared_image_challenge.md), including
its finding and §§1–4, was inspected at SHA-256
`8a3d47f958208e02120db90d7e76e56a8a6533b76243dd1cc464e95c0c220f75`.
Its 10398-byte content is preserved at the beginning of the later file.
At the subsequent source check the whole appended file had SHA-256
`86e12a394979c6692b0328efd51e5c7727dd2b61e3d8aedd7b9028ecc108fe78`.
The later §§5–7 are **outside this review**; the whole-file identifier does
not imply acceptance of that suffix.

Dependencies inspected or reused at their already accepted scope are:

- The [terminal interval contribution](terminal_capacity_contribution.md),
  SHA-256 `4321df52d981bb2adfadaf6d03f920ddaf932af02c7f7804a52633c9b0321b78`,
  and its [independent review](terminal_capacity_review.md).
- The exact connector and cell-transfer argument accepted in
  [joint_capacity_review.md](joint_capacity_review.md).
- The [profile packet](profile_capacity_certificate.md), §§2–4, SHA-256
  `001a04414c5de49768cdca8ad769847741c325f24835bc7970d5a73bdecf9d60`,
  and the separate accepted [all-length review](all_length_capacity_review.md).
  These supply the imported $893735$ cap and $\mathcal G_3$ identity used
  in the new contribution's §4.
- Adopted SRBC's geometry and common context, directly inspected earlier at
  Git blob `9c3d650e8454f42145fe9bde22e4ec238c443243`.

All new mathematical checks here were done by hand from the affine maps and
exact rational expressions. No research code, trajectory run, word census,
or new parameter sweep was executed. Document hashes only identify sources.
This is an independent mathematical review, not an external-priority or
canonical-adoption certificate.

## 2. Occurrences, the merged prefix, and source-unit admission

Both counts use six odd-to-odd transitions. An $L_6$ start has seven low
states. An $E_5$ start is the last low state before one high state, followed
by five low states. Their first successors have opposite low/high status,
so the same actual start cannot belong to both. On a least-period cycle,
the unique actual six-step predecessor of a fixed terminal occurrence also
shows that their terminal occurrences are disjoint.

This occurrence disjointness does not make the corresponding real images
disjoint. The proposed proof correctly retains their multiplicities instead
of using occurrence disjointness as a one-copy image bound.

Using the source's notation, the two $(1,2)$ pieces have adjacent source
intervals $[m,a)$ and $[a,b)$ and exactly the same affine formula
$(9v+5)/8$. Their union is $[m,b)$, with no missing or duplicated seam.
They also have the same native class and source-unit predicate. Merging
them therefore removes an artificial subdivision without discarding a
different valuation word or an arithmetic phase.

Direct substitution verifies all four prefix progressions:

| Prefix | Native source | Forced image |
|:---:|:---|:---|
| $(1,2)$ | $v=11+16t$ | $z=13+18t$ |
| $(2,1)$ | $v=9+16t$ | $z=11+18t$ |
| $(2,2)$ | $v=1+32t$ | $z=1+18t$ |
| $(1,3)$ | $v=19+32t$ | $z=11+18t$ |

The moduli retain final oddness, hence exact valuations. The height
intervals in the source then select the stated actual low/high patterns.
The prime-to-three condition remains $3\nmid v$. On any full six-step
native source progression, its modulus is a power of two, so this removes
exactly one progression-index class modulo three. The proof does not
replace it by the automatically weaker condition on the terminal image.

The four two-step image intervals are
$[r,2m)$, $[v_H,2m)$, $[m,\ell)$, and $[m,p)$.
Consequently

```math
U=I\setminus[\ell,r),\qquad
D=[m,p)\cup[v_H,2m),
```

and $|D|=5m/8-3/16$. Their multiplicity is exactly
$\mathbf1_U+\mathbf1_D$.

On the lower overlap the two prefix image classes have residues 1 and 2
modulo nine. On the upper overlap they have residues 2 and 4. A common
remaining four-step word maps $z$ to $(81z+\rho)/2^A$. Equal final
residues modulo 729 would imply $9\mid z_1-z_2$, contradicting these
phases. Refining to a full native six-step word does not change the fixed
prefix residue modulo nine. Since the final states are odd, the classes
modulo $2\cdot729$ remain distinct as well.

Thus the doubled physical overlap really carries two different candidate
native image classes. The argument neither merges those classes nor assumes
that either one necessarily has a point in every short physical interval.

## 3. Complete four-step partition and the ten composite cells

**The four-step table is correct and complete.** Composing the two affine
branches gives the five words $1212,1221,2121,2122,2212$ on the stated
successive input intervals. The two new cut points are the relevant
preimages of $a$:

```math
\alpha=\frac{32m-23}{27},\qquad
\beta=\frac{128m-119}{81}.
```

The potentially restrictive comparisons in the displayed endpoint ordering
are

```math
\alpha-r=\frac{13m-319}{216},\qquad
\beta-v_H=\frac{13m-319}{162}.
```

They are positive exactly under the stated height guard. The other required
comparisons hold on that domain. This verifies the complete strict ordering
in SI.3, rather than assuming the four-step cells from a sampled orbit.

As an independent check on the table, its five final images, in increasing
terminal order, are:

| Four-step input cell | Final image |
|:---|:---|
| $[\beta,d)$ | $[m,\ell)$ |
| $[d,2m)$ | $[r,(162m+143)/128)$ |
| $[m,\alpha)$ | $[(81m+85)/64,c)$ |
| $[\alpha,a)$ | $[v_H,(54m+37)/32)$ |
| $[a,\beta)$ | $[(27m+23)/16,2m)$ |

These are disjoint images of the injective $F_m^4$. Their four successive
gaps have lengths $3/16$, $27/128$, $1/4$, and $9/32$.
The first two gaps lie below $a$, and the other two lie above it.

The merged $(1,2)$ image meets all five input cells. The $(2,1)$ image
begins at $v_H$ and meets only the last three. Each lower prefix image ends
before $\alpha$ and meets only the first cell. Thus there are exactly
$5+3+1+1=10$ composite cells. The erased low/high seam inside the merged
$(1,2)$ family is not a new native word boundary.

The final threshold classification is also correct:

| Prefix | Below $a$ | Above $a$ | Crossing $a$ |
|:---:|---:|---:|---:|
| $(1,2)$ | 2 | 3 | 0 |
| $(2,1)$ | 2 | 1 | 0 |
| $(2,2)$ | 0 | 0 | 1 |
| $(1,3)$ | 0 | 0 | 1 |

For the two crossing cells, the common lower endpoint is
$(81m+85)/64<a$; their upper endpoints are respectively
$(1458m+1927)/1024$ and $(1458m+1765)/1024$, both above $a$.
For the merged upper family the first final endpoint is already
$F_m^4(r)>a$, and the corresponding upper portion for $(2,1)$ begins
at $(243m+319)/128>a$. The two lower final intervals in each of those
families are exactly $[m,\ell)$ and $[r,(162m+143)/128)$.
This explicitly accounts for every cell and both crossings.

## 4. Multiplicity-weighted lengths and the finite error

**ACCEPT SI.4–SI.6 and the final coefficient.** Applying the verified table
to $D$ gives exactly the four displayed intervals in SI.4. The first two
are below $a$, the third crosses it, and the fourth is above it. Direct
subtraction gives

```math
|F_m^4(D)\cap[m,a)|=\frac m3-\frac{281}{384},
```

```math
|F_m^4(D)\cap[a,2m)|=
\frac{295m}{1536}-\frac{1337}{3072}.
```

For $U$, begin with the full image $F_m^4(I)$. The source gap
$[\ell,r)$ has length $3/16$, lies wholly in the $1212$ cell, and maps
above $a$ with derivative $81/64$. Its image length is therefore
$243/1024$. Subtracting the image gaps and this removed interval gives

```math
|F_m^4(U)\cap[m,a)|=
\frac{m-1}{3}-\frac3{16}-\frac{27}{128}
=\frac m3-\frac{281}{384},
```

```math
|F_m^4(U)\cap[a,2m)|=
\frac{2m+1}{3}-\frac14-\frac9{32}-\frac{243}{1024}
=\frac{2m}{3}-\frac{1337}{3072}.
```

Adding the $U$ and $D$ lengths, rather than taking their union once, gives
the exact multiplicity totals

```math
\frac{2m}{3}-\frac{281}{192},\qquad
\frac{1319m-1337}{1536}.
```

Every full word has six odd transitions, so its terminal progression step
is $2\cdot3^6$. The already accepted same-source terminal lemma gives
densities $1/3$ below $a$ and $1/2$ above it in that progression index.
Its finite errors are strictly below $4/3$, 2, and $7/3$ for a lower,
upper, or crossing cell respectively. The shared phase is retained inside
each crossing cell; no cross-family phase identification is assumed.

Using the established cell classification, the total error is strictly less
than

```math
4\frac43+4\cdot2+2\frac73=18.
```

The leading contribution is

```math
\frac{2m/3-281/192}{6\cdot3^6}
+\frac{(1319m-1337)/1536}{4\cdot3^6}
=\frac{6005m-8507}{18432\cdot3^6}.
```

This proves SI.1 with its strict inequality. The summation respects the
different native histories on overlapping real images. Only within each
family is disjointness used to retain the original interval-count argument.
There is no ordinary one-copy union pooling and no extra canonical charge.

## 5. Fixed cap, small-height control, and the imported corollary

At $M=893735$, direct multiplication gives

```math
6005M-8507=5366870168,
\qquad18432\cdot729=13436928,
```

```math
5366870168=399\cdot13436928+5535896.
```

The leading fraction is strictly below 400, and adding 18 proves
$L_6+E_5<418$, hence $L_6+E_5\le417$, throughout the guarded range
with $m\le M$.

The remaining range is correctly covered separately. For
$1<m\le319/13<25$, the earlier terminal formulas give

```math
L_6<\frac{201}{26244}+\frac{43}{3}<15,
\qquad
E_5<\frac{201}{26244}+\frac{37}{3}<13.
```

Thus $L_6\le14$ and $E_5\le12$. Their sum is at most 26 and therefore
also at most 417. This covers the endpoint of the guarded range and imports
no new lower-minimum or convergence assumption.

For the §4 corollary, the cited profile packet has a separate accepted
review of its $893735$ cap and all-length identity. Its actual §§2–4 were
also inspected here. The additional two capacities at that cap are

```math
H_4=827+\frac{5681}{8748},\qquad
H_6=105+\frac{11513}{78732},
```

so $E_4\le827$ and $E_6\le105$. Its same-cycle identity reads
$\mathcal G_3=6597-4h+3R+K_3$, with nonnegative $R,K_3$.
Consequently

```math
6597-4h\le\mathcal G_3\le417+827+105=1349,
```

which gives $h\ge1312$ exactly. This is an application of that separately
reviewed packet, not an implicit review of the later shared-image suffix.

The displayed older profile indeed has $L_6=286$ and $E_5=284$, hence
$L_6+E_5=570>417$. It therefore fails the new geometric constraint while
remaining a valid witness for the previous, weaker capacity-total projection.
No native realization was supplied by that older profile, so there is no
conflict with its earlier scoped acceptance.

## 6. Disposition and limits

The new fixed-depth geometric claim and its stated §4 consequence are
accepted on their explicit domains and dependencies. The proof preserves
one actual path per occurrence, the source-unit filter, native phase,
terminal-minimum condition, and the correct overlap multiplicity.

The review does not assert optimality of the error 18 over all dynamical
configurations, native attainment of a surviving profile, a universal new
connector theorem, external novelty, or exclusion of the entire target row.
The appended feedback and profile construction in §§5–7 are not covered.
No later parent assembly inherits acceptance merely from the unchanged
reviewed prefix.
