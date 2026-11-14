# Unused band predecessors of an upper 113 return

Date: **2026-11-13, America/Los_Angeles**.
Author: JASPER3 helper circle_challenge.
Status: **analytical challenge/contribution; independent review required**.
JASPER3 supplied the construction and proposed occupancy inequality. This note
checks its hypotheses and collisions, gives an abstract extension, and records
sharp limits of this particular chain. It is not a sole independent review of
the terminal capacity to which this author contributed.
No research code, publication, external model, formal check, or frozen-file
edit was performed.

Source context: [frozen /02 §§2,6](../2026-11-13-sr03-JASPER3-02-work.md),
SHA256 4f646d157879f781938ed40e0b3ec8b4bd4812fdc6b21560677444d1d63920bc.
In particular, $N_r^+(m)$ counts all positive odd three-unit starts whose
actual states $x_0,\ldots,x_r$, including the start, lie in $I=[m,2m)$ and
whose next odd state $f(x_r)$ is at least $m$. The same source proves

```math
N_r^+(m)<T_r(m)
=\frac{8m+1}{36\cdot3^r}+2r+\frac73.
```

## Finding

The proposed occupancy inequality is valid under the stated assumptions:

```math
\boxed{L_r+B_r+B_{r-1}\le N_r^+(m)<T_r(m)}
\qquad(1\le r<u),\qquad B_0:=B_1.
\tag{UP.1}
```

Here $B_t$ counts only actual upper-$113$ returns defined below, with following
low-episode length at least $t$. The two added starts are native, prime to
three, in the same numerical band, mutually distinct across all counted
returns, and absent from the actual cycle.

There is a useful adverse boundary: this construction supplies exactly two
successive unused band predecessors. The next smaller predecessor is below
$m$, while the next larger admissible one is above $2m$. The corresponding
$122$ return supplies no low predecessor at all.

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
$N_r^+(m)$ population. This proves the first inequality in (UP.1).

## 3. A reusable first-entry occupancy lemma

More generally, suppose distinct low cycle entries $y_i$ have supplied
native chains

```math
z_{i,d}\to\cdots\to z_{i,2}\to z_{i,1}\to y_i,
```

with every supplied state in $I$ and prime to three, and every $z_{i,j}$
off the cycle. Each such state first reaches the cycle after exactly $j$
odd transitions, at $y_i$.

The pair consisting of this first-entry time and first-entry point is unique
for a deterministic orbit. Thus nodes labeled by different pairs $(i,j)$
cannot coincide. If $B_t$ counts these entries whose following low episodes
have length at least $t$, then

```math
L_r+\sum_{j=1}^{d}B_{\max\{1,r-j+1\}}\le N_r^+(m).
\tag{UP.4}
```

For varying chain lengths, retain the additional condition that the supplied
chain has depth at least $j$ in the $j$th summand. Multiple chains into one
entry require their actual shared nodes to be deduplicated; the lemma does
not authorize counting overlapping predecessor trees as separate resources.
It also does not assert that longer chains exist.

## 4. Sharp limits of this particular construction

**No third low predecessor.** Since $z\equiv2\pmod3$, its odd predecessors
use odd exponents. The first two possible exponents give

```math
\frac{2z-1}{3}=\frac{v-1}{2}<m,\qquad
\frac{8z-1}{3}=2v-1>2m
```

under (UP.3) and $m\ge3$. Larger admissible exponents give still larger
values. Hence $z$ has no odd predecessor in $I$. The chain in (UP.2) cannot
be extended by another low state.

**Lower-$113$ returns.** If (UP.3) fails, the small predecessor $x$ lies
below $m$. It does not belong to $N_r^+(m)$ for $r\ge1$, nor does the path
from $z$ through that $x$. Such a below-minimum off-cycle ancestor does not
contradict the existence of the cycle; the cycle minimum constrains only
its own states.

**The $122$ contrast.** A native $122$ return has
$v=43+64t$ and $y=(27v+23)/32=37+54t$, hence $y\equiv1\pmod3$.
Its odd predecessors require even exponents. The smallest possible one,
at exponent two, is

```math
\frac{4y-1}{3}=\frac{9v+5}{8}=H_2\ge2m.
```

Every larger admissible predecessor is higher. Thus this endpoint has no
odd predecessor in the low band and cannot be charged by the same
construction.

## 5. Prior, gain, and next missing implication

Cycle permutation/unique in-cycle predecessor, inverse native arithmetic,
and SRBC's all-start capacity are prior mechanisms. The terminal filter and
$T_r$ bound are inherited unchanged. The added information is an explicit
set of **unused ordinary starts**, forced by specified actual returns, which
competes with cycle starts in that same capacity.

No additional numerator or product budget is introduced. Nor is there a
generic contradiction from having a smaller ancestor.

To obtain an unconditional gain, one must now force enough upper-$113$
returns with the requisite following episode lengths, or supply other
distinct unused band chains on actual branches. The contributions of $113$
and $122$ to the connector's total shortcut exponent are both five; that
scalar alone gives no distinction between them. The upper threshold also
requires actual numerical placement, which the low/high length profile
does not provide. No lower bound on $B_r$ is established here.

## 6. Material scope check: occupancy in the full six-step union

This is an authorship clarification of the frozen /02 ten-cell argument,
not its independent review. Let $f$ be the actual odd map. Define two sets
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

The frozen [shared-image proof §§1–3](../2026-11-13-sr03-JASPER3-02-files/shared_image_challenge.md)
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
resource. The conclusion awaits the separately assigned independent review;
the frozen /02 file is not modified.
