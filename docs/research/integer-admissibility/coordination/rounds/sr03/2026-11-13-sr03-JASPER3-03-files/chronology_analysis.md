# Two-neighbor native capacity and the 1313 boundary

Date: **2026-11-13, America/Los_Angeles**.
Author: JASPER3 helper circle_challenge, under wave-3 direction commit
fe6fb9b6e854f9327767f0075670efe94cd92388.
Status: **new analytical contribution; independent review required**.
JASPER3 supplied the prepend-two discriminator for $E_4$; this note verifies
it and supplies the general neighbor count and exact defect identity.
This author materially contributed to the terminal lemma and is not its
independent reviewer. No research code, external model, formal check,
publication, or edit to frozen /01 or /02 was performed.

Sources read: frozen [JASPER3/02](../2026-11-13-sr03-JASPER3-02-work.md),
SHA256 4f646d157879f781938ed40e0b3ec8b4bd4812fdc6b21560677444d1d63920bc;
its [shared-image companion](../2026-11-13-sr03-JASPER3-02-files/shared_image_challenge.md),
SHA256 bb344eaecf130e97cc6cf80e740caea644e2f894a67a2caa2a62e3ec7fe7b806;
and the definition of $K_p$ in the
[profile certificate §2](../2026-11-13-sr03-JASPER3-02-files/profile_capacity_certificate.md).
Use adopted SRBC's band geometry through the parent source pin
9c3d650e8454f42145fe9bde22e4ec238c443243.

## Finding

The reviewed $h=1313$ projection boundary has no actual chronological
realization if the lemma below is accepted. It requires $E_4=825$ and all
low episodes of length at least three. Each such singleton-high junction
therefore supplies one seven-transition native window with two extra low
steps before the connector. The same injective image mechanism bounds their
number by 104 at $m\le891503$.

The reusable conclusion is a constraint on **neighboring** low episodes:
many long episodes after a singleton high require short preceding episodes,
with an exact charge to the existing defect $K_p$. This retains information
discarded by the separate episode totals.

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

## 4. The reviewed 1313 boundary fails this chronological attachment

The frozen /02 conclusion, conditional on $h=1313$, supplies
$m\le891503$, $K_3=0$ and $E_4=825$. Its $K_3=0$ condition already forces
every low episode to have length at least three. Therefore

```math
J_{3,4}=E_4=825.
```

But (CH.4) at $M=891503$ gives

```math
J_{3,4}<
104+\frac{72389}{78732}<105,
```

so $J_{3,4}\le104$, a contradiction.

The defect form describes the missing chronological resource more precisely.
At this same cap,

```math
J_{2,4}<284+\frac{2405}{26244}<285,\qquad
J_{3,4}\le104.
```

Hence if $E_4=825$ on any actual cycle with this cap, then at least 541
selected preceding episodes would have length one, and at least 721 would
have length at most two. Equivalently, (CH.5) forces

```math
K_3\ge D_{3,4}
=2E_4-J_{2,4}-J_{3,4}
\ge1650-284-104=1262.
```

This contradicts zero defect without assigning surrogate integer values or
testing only another scalar root inequality. The explicit /02 profile
survives its stated projection but fails this necessary neighbor constraint.
No optimized successor high-count floor is claimed here.

## 5. Prior comparison and remaining freedom

The native progression, source-unit filter, terminal gate and interval
errors are inherited. For $p=1$, (CH.4) is exactly the existing incoming
$E_r$ bound, not a new result. The new interface is the actual low history
before the connector, together with the ordered-neighbor identity (CH.5)
and its charge to the already defined $K_p$.

The tempting inference that neighboring low lengths can be assigned
independently once their totals fit is false at this boundary: the resulting
ordinary integer windows must inhabit one injective, higher-depth image
family. Conversely, the present argument does not construct the remaining
native episode-start phases, their exponents, or canonical ranks, and does
not establish a universal recovery obstruction. Singleton-high junctions
are essential to (CH.2); a double-high connector needs its own chronological
and image analysis, not an assumed copy of this injectivity statement.

This completes the requested partial. The next action is independent review
of (CH.3)–(CH.6) and the boundary attachment. All /01 and /02 material remains
frozen.
