# SR03 — Neighbor episodes and unused native starts

2026-11-18. Canonical integration of independently reviewed SR03 statements.
This file follows the [Research Results File Standard](../../../../results-file-standard.md).
Cycle-only JASPER3 chronology and inventory interfaces, with all native placement and minimum hypotheses retained.
Source-preserving equation tags are retained; theorem IDs below are canonical.
[Adoption, independent reviews and dispositions](../../../coordination/rounds/sr03/2026-11-18-sr03-CPR1-10-int.md).

## Common Result Context

Use the accelerated odd map $f(v)=(3v+1)/2^{v_2(3v+1)}$ on one hypothetical
least positive nontrivial cycle with $u$ distinct odd states and true minimum
$m>1$. Low means $[m,2m)$, high means at least $2m$. All cyclic odd states are
prime to three. This cycle population is not the population of open near returns.
Let $L_r$ count actual starts whose next $r$ odd transitions stay low, and let
$N_r^+(m)$ count ALL positive odd three-unit starts whose states numbered
$0,\ldots,r$ lie low and whose next odd state is at least $m$.
Let $E_r=J_{1,r}$ and define the already used predecessor defect by

```math
K_p=\sum_i(p-\ell_i)_+ +\sum_i s_{i-1}\min\{p,(2p-\ell_i)_+\}.
```

The native low-map geometry and source/terminal filters are imported from
[SRBC](SR02-band-capacity-results.md). The stronger finite terminal capacity
and six-step union are imported at their exact reviewed source definitions:
[JASPER3/02 §6](../../../coordination/rounds/sr03/2026-11-13-sr03-JASPER3-02-work.md)
and [shared-image derivation §§1–3](../../../coordination/rounds/sr03/2026-11-13-sr03-JASPER3-02-files/shared_image_challenge.md).
The union counts ordinary admissible starts, not only cycle members.
These source interfaces are adopted only as used in SRNC-R3/R4; their unrelated
numerical strata and scalar count projections are not new canonical results.

The real low-band map and singleton-high connector, on their stated band
branches, are

```math
F_m(v)=\begin{cases}(3v+1)/2,&m\le v<(4m-1)/3,\\
(3v+1)/4,&(4m-1)/3\le v<2m,\end{cases}
```

```math
\Psi_m(v)=\begin{cases}(9v+5)/8,&(4m-1)/3\le v<(16m-5)/9,\\
(9v+5)/16,&(16m-5)/9\le v<2m.\end{cases}
```

Native use retains the corresponding exact exponent word (respectively
$1$ or $2$, and $12$ or $13$), source three-freeness, terminal oddness and
terminal minimum gate. These real branch maps alone do not assert admission.

<a id="srnc-r3"></a>
## SRNC-R3 — Two-neighbor native capacity

**Status: Proved.** **Bound Result.**

For one hypothetical **least positive odd cycle** with distinct odd
states, true minimum $m>1$, and low band $I_m=[m,2m)$,
write consecutive low-episode lengths $\ell_i\ge1$ and following high-block
lengths $k_i\ge1$ in actual cyclic order, with
$s_i=\mathbf1_{\{k_i\ge2\}}$.
For $p,r\ge1$, $p+r<u$, define

```math
J_{p,r}=\sum_i(1-s_i)
\mathbf1_{\{\ell_i\ge p\}}\mathbf1_{\{\ell_{i+1}\ge r\}}.
\tag{SRNC-P8}
```

The **same** native map containing the last $p$ low states,
one singleton-high connector and first $r$ following low states
has $p+r$ odd transitions, at most $p+r$ image cells and one fixed
native residue progression per cell. Under the inherited SRBC
source-three-freeness and terminal minimum gate,

```math
\boxed{
J_{p,r}<\frac{8m+1}{36\cdot3^{p+r}}
 +2(p+r)+\frac13.
}
\tag{SRNC-P9}
```

With inherited $E_r=J_{1,r}$ and predecessor defect $K_p$,
set $D_{p,r}=\sum_i(1-s_i)
\mathbf1_{\{\ell_{i+1}\ge r\}}(p-\ell_i)_+$.
The *chronological* identity is

```math
\boxed{D_{p,r}=(p-1)E_r-\sum_{j=2}^{p}J_{j,r}\le K_p.}
\tag{SRNC-P10}
```

The inequality is on **ordered neighboring episodes**, not independently
available low fragments. $p=1$ is inherited, not a new capacity theorem.

<a id="srnc-r4"></a>
## SRNC-R4 — Unused low-band predecessor occupancy

**Status: Proved conditional.** **Bound Result.**

For a double-high 113 motif, let its actual last-low source satisfy
$v\ge\gamma_m=(16m-1)/9$. The source is in the 113 native
class $v=55+64t$; its next low is $y=(27v+19)/32=47+54t$.
The two explicit odd off-cycle low-band predecessors of $y$ are

```math
x_{\rm off}=(9v+1)/16=31+36t,\qquad
z_{\rm off}=(3v-1)/4=41+48t,\qquad
z_{\rm off}\xrightarrow{2}x_{\rm off}\xrightarrow{1}y.
\tag{SRNC-P11}
```

The threshold ensures $m\le x_{\rm off},z_{\rm off}<2m$.
Neither can be on the cycle: $y$ already has its own high-block
predecessor on the cycle, and a second predecessor would violate
the permutation of distinct cycle states. These added starts are
distinct across supplied selected returns (including cross-type),
by injectivity and the on/off-cycle contradiction; they are
disjoint from the actual low starts.

Let $B_r$ count only those **selected upper-113 returns** whose
following low episode has length at least $r$, with $B_0=B_1$.
If $L_r$ counts actual all-low $r$-window starts, the *same original*
capacity pool, including off-cycle admissible starts, gives

```math
\boxed{
L_r+B_r+B_{r-1}\le N_r^+(m)
<\frac{8m+1}{36\cdot3^r}+2r+\frac73,\quad 1\le r<u.
}
\tag{SRNC-P12}
```

The inherited full six-step shared-image pool also gives, for
$m>319/13$,

```math
\boxed{
L_6+E_5+B_6+B_5
<\frac{6005m-8507}{18432\cdot3^6}+18.
}
\tag{SRNC-P13}
```

The counting bound applies to the union of eligible *native starts*,
not only starts that happen to belong to the cycle. There is **no**
independent correction, canonically assigned rank, or extra global
capacity added by these off-cycle starts. The exhibited inverse
chain stops after exactly two low-band levels; lower 113 and 122
motifs do not produce the same chain. The actual upper-strip timing
gate's four surviving $(\ell,A)$ choices for $1\le\ell\le12$ are
conditional placement data; they do not force positive $B_r$.
JASPER's explicit formal solution with **zero** $B_r$ proves
the insufficiency of those two scalar clock totals, not viability
of an integer cycle.


## Derivation of the neighbor and occupancy interfaces

## 1. One actual cycle and a two-neighbor count

Use the same least positive integer cycle, actual minimum $m>1$, and
$I=[m,2m)$. Its low episodes have lengths $\ell_i\ge1$; the high block after
episode $i$ has length $k_i$, and $s_i=\mathbf1_{\{k_i\ge2\}}$.
For integers $p,r\ge1$, with the explicit guard

```math
b:=p+r<u,
```

define

```math
J_{p,r}:=\sum_i(1-s_i)
\mathbf1_{\{\ell_i\ge p\}}\mathbf1_{\{\ell_{i+1}\ge r\}}.
\tag{CH.1}
```

In particular $J_{1,r}=E_r$. This is an ordered neighbor count on one cycle,
not a product of marginal episode populations.

For each counted junction, start at the first of the last $p$ low states of
episode $i$. Follow $p-1$ low transitions to its last low state, the actual
singleton-high connector, and then $r-1$ low transitions in episode $i+1$.
The real map is

```math
\Phi_{p,r}=F_m^{r-1}\circ\Psi_m\circ F_m^{p-1},
\tag{CH.2}
```

on the domain where $F_m^{p-1}$ reaches the connector's interval. It has
exactly $(p-1)+2+(r-1)=b$ odd transitions. Distinct counted junctions have
sources in different preceding low episodes, hence distinct source states.

## 2. Finite native bound, including cells and endpoints

Write $a=(4m-1)/3$ and $d=(16m-5)/9$. The known singleton connector has domain
$[a,2m)$, two affine branches separated at $d$, and disjoint images in $I$.
It is injective. Each $F_m^j$ is likewise injective on its band domain.

The prefix $F_m^{p-1}$ has at most $p$ word cells. Restricting its image to
$[a,2m)$ only trims or discards each affine cell; it cannot split a surviving
cell into two components. The connector's single branch boundary $d$ has at
most one preimage under that injective prefix, so adds at most one cell.
The suffix $F_m^{r-1}$ has at most $r-1$ internal boundaries; each has at most
one preimage under the injective preceding composition. Thus

```math
C\le p+1+(r-1)=b.
\tag{CH.3}
```

All resulting image intervals are half-open, disjoint subsets of $I$.
For $p=1$ this recovers the original $r+1$-cell connector count, including
its treatment of the domain boundary.

On a complete $b$-transition word of exponent sum $A$, the native source
modulus is $2^{A+1}$, including terminal oddness. Its terminal progression
has step $2\cdot3^b$. The same source is prime to three, excluding one
index class modulo three. The actual terminal is low and its next odd
successor is at least $m$. Therefore the already proved terminal gate,
its densities $1/3$ below $a$ and $1/2$ above, and its shared-phase
crossing-cell error apply to this very progression.

Disjoint image lengths give the leading contribution
$(8m+1)/(36\cdot3^b)$. At most one image cell straddles $a$, so the total
error is at most $2C+1/3$. Consequently

```math
\boxed{
J_{p,r}<\frac{8m+1}{36\cdot3^{p+r}}+2(p+r)+\frac13.
}
\tag{CH.4}
```

The proof preserves the actual source, the connector's high state, all
intermediate low states, the last-oddness bit, and the terminal minimum
gate. No independently favorable prefix is attached to a different suffix.
The conservative $C\le b+1$ count would also suffice to reject the boundary.

## 3. Exact predecessor-defect identity

For $p\ge2$ define the short-predecessor deficit selected by these same
singleton-high junctions:

```math
D_{p,r}:=\sum_i(1-s_i)\mathbf1_{\{\ell_{i+1}\ge r\}}
(p-\ell_i)_+.
```

Since $\ell_i\ge1$,

```math
(p-\ell_i)_+=\sum_{j=2}^{p}\mathbf1_{\{\ell_i<j\}}.
```

Summing on the selected junctions gives the exact chronological identity

```math
\boxed{
D_{p,r}=(p-1)E_r-\sum_{j=2}^{p}J_{j,r}.
}
\tag{CH.5}
```

The inherited defect is

```math
K_p=\sum_i(p-\ell_i)_+
+\sum_i s_{i-1}\min\{p,(2p-\ell_i)_+\},
```

so $0\le D_{p,r}\le K_p$. With

```math
U_b(m)=
\left\lceil\frac{8m+1}{36\cdot3^b}+2b+\frac13\right\rceil-1,
```

the resulting necessary inequality is

```math
\boxed{
K_p\ge(p-1)E_r-\sum_{j=2}^{p}U_{j+r}(m).
}
\tag{CH.6}
```

The simpler unweighted statement is also useful:
$E_r-J_{p,r}$ counts those selected junctions whose preceding episode has
length less than $p$. Thus at least $E_r-U_{p+r}(m)$ of the long following
episodes, when this difference is positive, must have short predecessors.
Equation (CH.5) retains their full length deficit instead of only their number.


## 1. Exact native paths and the numerical threshold

Let an actual least positive integer cycle have minimum $m\ge3$. Suppose
$v\in I$ is its last low state before exactly two high states, with
odd-step valuation word $113$ to the next low entrance $y$. Native terminal
oddness gives

```math
v=55+64t,\quad
H_1=83+96t,\quad H_2=125+144t,\quad y=47+54t.
```

Put

```math
x=\frac{9v+1}{16}=31+36t,\qquad
z=\frac{3v-1}{4}=41+48t.
\tag{UP.2}
```

They are odd, with $x\equiv1\pmod3$ and $z\equiv2\pmod3$. Direct identities

```math
3z+1=4x,\qquad 3x+1=2y
```

show that their actual odd transitions are exactly
$z\xrightarrow{2}x\xrightarrow{1}y$.

Restrict to the actual returns satisfying

```math
v\ge\frac{16m-1}{9}.
\tag{UP.3}
```

This is equivalent to $x\ge m$. It also implies $z\ge m$, since
$(16m-1)/9\ge(4m+1)/3$ for $m\ge1$. From $v<2m$ one gets

```math
x<\frac{18m+1}{16}<2m,\qquad
z<\frac{6m-1}{4}<2m.
```

Thus $x,z\in I$ with the required ordinary-integer and source-unit properties.
The equality case in (UP.3) is included.

## 2. Off-cycle status, collisions, and endpoint indexing

The actual cycle predecessor of $y$ is $H_2\ge2m$. If $x$ were a cycle
state, then $f(x)=y$ and least-cycle distinctness would force $x=H_2$.
This contradicts $x<2m$. Therefore $x$ is not on the cycle. Since
$f(z)=x$, $z$ is not on it either.

This uses uniqueness of the predecessor **within the least cycle**.
It does not assert that $y$ has only one predecessor among all integers.
It also rules out the equality case $x=m$ for an actual selected return,
since the actual minimum is on the cycle. Thus (UP.3) can be kept as a
weak selection threshold without harm, but an attained return has $x>m$.

For different selected returns, their $v_i$ and $y_i$ are distinct cycle
states. The affine maps in (UP.2) are injective, so all $x_i$ are distinct,
and all $z_i$ are distinct. A cross collision $x_i=z_j$ would imply

```math
y_i=f(x_i)=f(z_j)=x_j,
```

equating a cycle state and an off-cycle state. Hence all added starts are
pairwise distinct, and none coincides with a source counted by $L_r$.

Let the low episode starting at $y_i$ have length $\ell_i$.
The source $x_i$ supplies an $r$-transition all-low window precisely when
$\ell_i\ge r$. For $r\ge2$, $z_i$ supplies one when $\ell_i\ge r-1$.
At $r=1$, $z_i\to x_i$ already lies in the band, and its next odd state is
$y_i\ge m$; this explains the convention $B_0=B_1$.
Whenever the terminal is on the cycle, its following odd state is at least
the actual minimum, even if that successor leaves the low band.

Consequently the $L_r$ actual starts, the $B_r$ added $x$ starts, and the
$B_{r-1}$ added $z$ starts form disjoint subsets of the **same**
$N_r^+(m)$ population. This proves the first inequality in (SRNC-P12).


## 6. Material scope check: occupancy in the full six-step union

This derives the scope of the reviewed ten-cell argument on all ordinary
admissible starts. Let $f$ be the actual odd map. Define two sets
of ordinary positive odd three-unit starts, using the same band $I=[m,2m)$:

```math
\mathcal A=
\{v:f^j(v)\in I\ (0\le j\le6),\ f^7(v)\ge m\},
```

```math
\mathcal C=
\{v\in I:f(v)\ge2m,\ f^j(v)\in I\ (2\le j\le6),\quad
f^7(v)\ge m\}.
\tag{UP.5}
```

Cycle membership is not part of either definition. The sets are disjoint
because their first successors lie on opposite sides of $2m$.

Every start in $\mathcal A$ uses the all-low six-step map. Every start in
$\mathcal C$ uses the singleton-high connector followed by four low
transitions: from $v<2m$, a high first successor forces exponent one;
the immediate return into $I$ then forces exponent two or three on exactly
the two domains of $\Psi_m$. Thus no additional branches occur in this
larger population.

The frozen [shared-image proof §§1–3](../../../coordination/rounds/sr03/2026-11-13-sr03-JASPER3-02-files/shared_image_challenge.md)
counts all native source representatives in those word cells, subject to
the source-unit and terminal-minimum conditions. None of its ten per-cell
counts requires the representatives themselves to be cycle states. The
adjacent $(1,2)$ domains still merge with identical affine map, source
cylinder and terminal predicate. Other overlapping images still retain
their two native phases and their multiplicities.

Consequently the same proof actually establishes

```math
|\mathcal A\cup\mathcal C|
<
\frac{6005m-8507}{18432\cdot3^6}+18
\qquad(m>319/13).
\tag{UP.6}
```

Actual $L_6$ starts belong to $\mathcal A$; actual $E_5$ sources belong to
$\mathcal C$. The $B_6$ unused $x$ starts and $B_5$ unused $z$ starts belong
to $\mathcal A$. Section 2 proves that these added starts are all distinct
and off-cycle, so they are disjoint from both actual populations. Therefore

```math
\boxed{
L_6+E_5+B_6+B_5
<
\frac{6005m-8507}{18432\cdot3^6}+18
}\qquad(m>319/13).
\tag{UP.7}
```

This consumes unused capacity in one full source inventory. It neither
counts the overlapping real images once nor charges a new correction
resource.
## Open boundary

The selected upper-113 population may be empty. No lower bound for its occupancy,
ordinary phase realization or global row exclusion follows. Two scalar clock
constraints do not supply that occupancy. The 1314 floor remains a calibration
at its source, not an additional theorem promoted here.

## Source and review map

Derived from [2026-11-16-sr03-QUARTZ3-04-prop.md](../../../coordination/rounds/sr03/2026-11-16-sr03-QUARTZ3-04-prop.md), with exact source
pins, independent delta review and integration changes recorded in the adoption
receipt above. Historical proposals and reviews remain frozen. No external
priority claim or generic cycle exclusion is asserted.
