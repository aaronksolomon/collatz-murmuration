# Terminal minimum safety and shared-image capacity

Date: 2026-11-13, America/Los_Angeles.
Author: analytical helper `circle_challenge`, contributing to JASPER3 wave 2.
Authority: scoped analytical task under direction commit
`004187898b3c8e6e53973c503ee7d40aba7acc62`.
Status: **candidate derivation; independent review pending**. JASPER3 derived
the coarse terminal filter and a valid split-image bound independently in
parallel. This helper supplies the derivation below and the sharper common-phase
rounding bound. No research code, new search, remote edit, or prospective review
verdict is supplied. JASPER3/01 remains frozen.

## Current finding

One necessary condition on the **same terminal state** improves SRBC's shared
image capacity. The terminal odd state of an all-low window must have its next
odd iterate at least the actual cycle minimum. Combining that condition with
the window's native odd-terminal progression and its source three-unit condition
retains one half of the progression indices before numerical height is used.
Using the height-dependent exact condition gives a stronger weighted capacity.

The proposed bounds, in SRBC notation, are

```math
L_b<\frac{m}{4\cdot3^b}+2(b+1),
\tag{TC.1}
```

and, more strongly,

```math
L_b<\frac{8m+1}{36\cdot3^b}+2b+\frac73.
\tag{TC.2}
```

The slightly weaker constant $2b+10/3$, obtained by separately bounding the
two halves of a straddling image cell, is also valid. The improvement to $7/3$
uses their shared arithmetic phase; it does not assume independently favorable
rounding on different parts of a cell.

## 1. Exact source hypotheses and one-window arithmetic

Use [SRBC-R1 and its proof](../../../../direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md#srbc-r1).
There is one actual positive integer cycle, actual minimum $m>1$, and $u$ odd
states. Its odd states are distinct and prime to three. For $1\le b<u$, $L_b$
counts cyclic windows of $b$ odd-to-odd transitions whose $b+1$ odd states lie
in the same half-open band $I=[m,2m)$.

SRBC partitions the real entrances of these internal windows into at most
$b+1$ half-open word cells $J_w$. The prescribed valuations are in $\{1,2\}$,
each word occurs in only one cell, and its affine map is

```math
y=F_m^b(x)=\frac{3^b x+\rho_w}{2^{E_w}},
\qquad E_w=\sum e_i.
```

Its **odd-terminal** native class has modulus
$M_w=2^{E_w+1}$, including the extra last-oddness bit. Write its points and
their terminal images as

```math
x=x_w+M_w t,\qquad
y=y_w+2\cdot3^b t,\qquad t\in\mathbb Z.
\tag{TC.3}
```

The image interval $K_w=F_m^b(J_w)$ is half-open, and the intervals $K_w$ are
pairwise disjoint subsets of $I$. The affine derivative gives exactly

```math
\frac{|J_w|}{M_w}=\frac{|K_w|}{2\cdot3^b}.
\tag{TC.4}
```

Since $M_w$ is a power of two, the source condition $3\nmid x$ removes exactly
one residue class of $t$ modulo three. The terminal state $y$ in (TC.3) is odd
already. These are conditions on one common entrance and its forced image,
not separately chosen source and endpoint witnesses.

## 2. Coarse terminal filter and its sharp interval discrepancy

If $y\in[m,2m)$ and its next odd iterate is at least $m$, then
$\nu_2(3y+1)\le2$. Indeed a valuation of at least three would give

```math
\frac{3y+1}{2^{\nu_2(3y+1)}}
<\frac{6m+1}{8}<m.
```

For odd $y$, this removes $y\equiv5\pmod8$. Along (TC.3), the step
$2\cdot3^b$ permutes the four odd residue classes modulo eight, so this removes
exactly one class of $t$ modulo four. By translating $t$ through the unique
appropriate CRT class, the two exclusions can be normalized to

```math
t\not\equiv0\pmod3,\qquad t\not\equiv0\pmod4.
```

Their joint allowed set is the periodic pattern

```math
\mathcal A=\{1,2,5,7,10,11\}+12\mathbb Z,
\qquad \text{density }1/2.
\tag{TC.5}
```

For every half-open real interval $J$ of length $s$,

```math
\#(\mathcal A\cap J)<\frac{s}{2}+2.
\tag{TC.6}
```

The constant two is sharp for this unrestricted interval/arithmetic model:
$[10,14+\epsilon)$ contains $10,11,13,14$, so its discrepancy is
$2-\epsilon/2$. This does not claim that every worst arithmetic phase is
attainable by an actual SRBC word cell.

For completeness, define the signed counting function $N_A(t)$ with
$N_A(t)=\#(\mathcal A\cap[0,t))$ for $t\ge0$, extended to the negative line
and by $N_A(t+12)=N_A(t)+6$. Then
$F_A(t)=N_A(t)-t/2$ is periodic, with $-1\le F_A(t)<1$. Counts on a half-open
interval are differences of $N_A$, proving (TC.6). The upper endpoint one is
a supremum immediately to the right of an allowed integer, not an attained
maximum under this counting convention; this preserves the strict inequality.

Applying (TC.6) to the index interval corresponding to $K_w$ gives

```math
N_w<\frac{|K_w|}{4\cdot3^b}+2.
```

Each actual window has a distinct source and is among these eligible points.
Summing over at most $b+1$ cells and using $\sum_w|K_w|\le m$ proves (TC.1).
The endpoint gate is only necessary for a full cycle; that is sufficient for
this upper bound. No full future realization is inferred from surviving it.

## 3. The exact one-step minimum-safe condition

Put

```math
a_m=\frac{4m-1}{3}.
```

For an odd terminal $y\in I$, its forced next odd iterate is at least $m$
if and only if either

- $\nu_2(3y+1)=1$, equivalently $y\equiv3\pmod4$; or
- $\nu_2(3y+1)=2$, equivalently $y\equiv1\pmod8$, and $y\ge a_m$.

The first case stays above $m$ throughout the whole band. In the second case
the condition is exactly $(3y+1)/4\ge m$. Higher valuations always fail.
Thus the lower region is $[m,a_m)$, and the upper region is $[a_m,2m)$;
the threshold belongs to the upper region. Equality at the minimum is allowed.

Use the same normalized index as in (TC.5). At index zero the terminal residue
is five modulo eight. Since $3^b$ is odd, the valuation-one residues are
exactly the **odd indices**, and the additional valuation-two residue is
exactly index two modulo four, independently of whether $b$ is even or odd.
Consequently, after retaining the source three-unit condition,

```math
\mathcal B=\{1,5,7,11\}+12\mathbb Z
\quad\text{is allowed below }a_m,
```

```math
\mathcal A=\{1,2,5,7,10,11\}+12\mathbb Z
\quad\text{is allowed at or above }a_m.
\tag{TC.7}
```

Their respective index densities are $1/3$ and $1/2$. The lower pattern has
the sharp discrepancy bound

```math
\#(\mathcal B\cap J)<\frac{|J|}{3}+\frac43.
\tag{TC.8}
```

For sharpness, $[5,7+\epsilon)$ contains two lower-pattern points and has
discrepancy $4/3-\epsilon/3$.

## 4. A shared-phase bound for the straddling cell

For the lower pattern define $N_B$ as above, with
$N_B(t+12)=N_B(t)+4$, and $F_B(t)=N_B(t)-t/3$. The following ranges hold:

```math
-\frac23\le F_B(t)<\frac23,\qquad
-1\le F_A(t)<1,\qquad
F_B(t)-F_A(t)\le\frac23.
\tag{TC.9}
```

They can be checked exactly from this one-period table. At an integer $q$,
the counting function excludes $q$ itself; immediately to its right it jumps
by one precisely when $q$ is allowed. Between integers the functions are
affine with their displayed negative density slopes.

| $q$ | $N_A(q)$ | $N_B(q)$ |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 2 | 1 |
| 4 | 2 | 1 |
| 5 | 2 | 1 |
| 6 | 3 | 2 |
| 7 | 3 | 2 |
| 8 | 4 | 3 |
| 9 | 4 | 3 |
| 10 | 4 | 3 |
| 11 | 5 | 3 |
| 12 | 6 | 4 |

For an index interval $[l,r)$ crossing the threshold at index coordinate
$c\in(l,r)$, its exact eligible count is

```math
N_B(c)-N_B(l)+N_A(r)-N_A(c).
```

Subtracting the weighted density length gives

```math
F_A(r)-F_B(l)+F_B(c)-F_A(c)<1+\frac23+\frac23=\frac73.
\tag{TC.10}
```

This is sharper than adding the independent constants $4/3+2=10/3$.
The constant $7/3$ is sharp for this common-phase interval model:
take $l=5$, $c=10$, $r=14+\epsilon$. There are two lower points and four upper
points, while the weighted length is $5/3+(4+\epsilon)/2$; the discrepancy
is $7/3-\epsilon/2$. Again this is an arithmetic sharpness control, not an
assertion of a native cycle or an attainable extremal SRBC cell.

The proof handles half-open boundaries without extra charges. If the threshold
is an endpoint of a cell, that cell lies entirely in its respective lower or
upper region and is not a straddling cell. If it is an interior point, its
possible integer state is assigned to the upper part exactly as required.

## 5. Summing the image cells

The image intervals $K_w$ are pairwise disjoint. Hence at most one has points
on both sides of $a_m$. Every uncut cell has discrepancy below two, and a
straddling cell has discrepancy below $7/3$. With at most $b+1$ cells, the
total discrepancy is therefore below

```math
2(b+1)+\frac13=2b+\frac73.
```

The weighted leading image contribution is at most

```math
\frac{|[m,a_m)|}{6\cdot3^b}
+\frac{|[a_m,2m)|}{4\cdot3^b}
=\frac{m-1}{18\cdot3^b}+\frac{2m+1}{12\cdot3^b}
=\frac{8m+1}{36\cdot3^b}.
\tag{TC.11}
```

This uses the disjoint **actual word images**, not a separate full-band
allowance for every word. Combining the density integral and discrepancies
proves (TC.2).

If the common-phase refinement is not used, splitting the one possible
straddling cell gives the valid weaker discrepancy
$2(b+1)+4/3=2b+10/3$. Both bounds are independent of the precise word phases
and maintain the same source, terminal state, and numerical threshold.

## 6. Fixed-row calibration and attribution boundary

At the already adopted moderate-row cap $m\le915263$ and $b=5$, (TC.2) gives

```math
L_5<\frac{7322105}{8748}+\frac{37}{3}
=849+\frac{2945}{8748}<850,
\qquad L_5\le849.
```

Combining this with SRBC's unchanged lower bound $6597-6h\le L_5$ would give

```math
h\ge958.
\tag{TC.12}
```

This calibration is a symbolic substitution, not a numerical search. The
weaker split-cell constant gives $L_5\le850$ at this cap and reaches the same
integer floor $h\ge958$. Neither conclusion needs the /01 episode catalogue,
the new 12-state episode cap, or the separate $h\ge890$ feedback refinement.

All conclusions here remain candidate mathematics until the independent
noncoauthor review. The claimed delta is the same-terminal minimum-safe filter
inside the native shared-image count. Affine cylinders, source three-unit
admission, image disjointness and the total correction resource are prior
mathematics. No additional canonical numerator charge is added to the capacity;
any later feedback must apply the existing charge once to the improved
same-cycle high count.

## Append-only review qualification, 2026-11-13 America/Los_Angeles

The comparison in the opening is qualified as follows. The height-sensitive
bound has a smaller leading coefficient than TC.1, but a larger remainder.
Its full right side is smaller exactly when $m>1+12\,3^b$, because coarse
minus height-sensitive equals $(m-1-12\,3^b)/(36\,3^b)$. Retain both bounds.
The moderate-row calibration uses the height-sensitive bound in its improving
range. The independent receipt is [terminal_capacity_review.md](terminal_capacity_review.md).
This qualification changes neither proof nor numerical consequence.
