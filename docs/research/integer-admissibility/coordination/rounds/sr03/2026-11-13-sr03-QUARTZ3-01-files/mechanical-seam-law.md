# QUARTZ3 — Mechanical-reference seam dispersion

Author: **QUARTZ3**, 2026-11-13 (America/Los_Angeles), with material
contributions from internal task `placement_prior`. Status: **Q3-L7, proved
candidate, independently accepted; not canonical adoption**. The
[independent review](independent-review-04.md) accepts the principal theorem
and proof and records the final written-draft qualifications. This artifact
belongs to [QUARTZ3/01](../2026-11-13-sr03-QUARTZ3-01-work.md).
The direct discrepancy proof below is stronger on this balanced reference
family than the coarse specialization of the
[general profile-transport law](profile-transport.md). No computation,
numerical search or formal check was run.

## Finding and domain

The hypotheses needed for a square-root seam burden can be proved on an
explicit reference family. On each positive coprime row

```math
0<u<n,\qquad \gcd(n,u)=1,\qquad
0<\varepsilon_{n,u}:=n-u\lambda_3<1,\qquad
\lambda_3=\log_2 3,
\tag{MS.1}
```

take the cyclic mechanical word $V$ with one-positions
$\lfloor nt/u\rfloor$, $0\le t<u$. Its positive rational fixed profile
has uniformly bounded height ratio, polynomially bounded peak, and exact
factor complexity $p_V(k)=k+1$ for $1\le k<n$.

Balancing each repaired arc against its complementary arc gives a sharper
uniform height estimate than substituting $C<6$ into the transport law.
Consequently an ordinary integer fixed point of a word obtained by rearranging
reference-contiguous pieces requires

```math
s=\Omega(\sqrt n)
\tag{MS.2}
```

broken reference adjacencies, with a finite inequality below. This holds for
each labeled rearrangement description, hence also for the minimum over
descriptions. At most four breaks are created by one arbitrary interval
exchange, so the corresponding exchange count also has a square-root lower
bound. No effective numerical onset, occurrence of a nontrivial integer
cycle, or statement outside the row domain (MS.1) is asserted.

The principal bound below has leading constant $\sqrt{2/\log_2 3}$ in the
broken-seam count. The weaker constant from the coarse $C<6$ transport
estimate is absorbed, not presented as a separate gain. Exact endpoint-specific
$K$ transport remains useful for particular permutations and for reference
profiles without this balanced coding.

The reference family is explicit and exists on every selected row; the
polynomial-height and bounded-ratio hypotheses are discharged below. This is
a necessary theorem about any integer cycle that might exist, not a claim
that such cycles form a nonempty family. External novelty and dominance
against the complete repository remain separate comparison questions.

## 1. Mechanical cyclic factors and branch multipliers

Use $T_0(x)=x/2$ and $T_1(x)=(3x+1)/2$. Put

```math
\Lambda:=2^n/3^u=2^{\varepsilon_{n,u}}\in(1,2),\qquad
\mathcal L:=\ln\Lambda=n\ln2-u\ln3.
\tag{MS.3}
```

The mechanical source bits obey

```math
V_j=\left\lceil\frac{(j+1)u}{n}\right\rceil
-\left\lceil\frac{ju}{n}\right\rceil,
\tag{MS.4}
```

with the formula extended cyclically. A length-$k$ cyclic factor beginning
at $j$ has odd count

```math
a=\left\lceil\frac{(j+k)u}{n}\right\rceil
-\left\lceil\frac{ju}{n}\right\rceil,
\qquad |a-ku/n|<1.
\tag{MS.5}
```

The strict discrepancy follows because the two ceiling errors lie in
$[0,1)$; no asymptotic distribution is used. Its homogeneous branch multiplier
is

```math
\alpha=3^a/2^k
=3^{a-ku/n}\Lambda^{-k/n}.
```

For every proper cyclic factor, including the empty factor, this gives

```math
\frac1{3\Lambda}<\alpha<3.
\tag{MS.6}
```

At the empty factor $\alpha=1$, which satisfies the same bounds. At a
nonempty proper factor, $0<k/n<1$ and (MS.5) give both strict inequalities.

The exact count

```math
p_V(k)=k+1\quad(1\le k<n)
\tag{MS.7}
```

is the mechanical factor formula in RWZ-R31a. The common RWZ context assumes
$2^n-3^u>1$, but this purely combinatorial assertion uses only
$0<u<n$ and coprimality, so it also covers the possible $2^n-3^u=1$
edge case of (MS.1). Explicitly, put $t_j=[ju-1]_n$. The prefix-count vector
of a factor starting at $j$ is
$\bigl(\lfloor(t_j+hu)/n\rfloor\bigr)_{h=0}^k$. As $j$ ranges over
the cycle, $t_j$ visits all $n$ residues. For $1\le h\le k<n$, the
$k$ threshold residues $n-[hu]_n$ are distinct and divide those residues
into $k+1$ nonempty cells with distinct count vectors. Taking successive
differences recovers the binary factors and proves (MS.7). This statement
does not use the separate displayed-row affine-identity hypotheses in
RWZ-R31c–e.

## 2. Positive rational fixed profiles and uniform range

The full map of any rotation of $V$ is

```math
F(x)=\Lambda^{-1}x+\beta,\qquad \beta>0.
```

There is at least one odd branch, every additive contribution is nonnegative,
and $\Lambda^{-1}<1$. Hence each rotation has a unique positive rational
fixed point, and these points form one positive rational profile
$(X_j)_{j\bmod n}$.

Let $m:=\min_jX_j$ and $H:=\max_jX_j$. Follow the reference word from a
maximum to a minimum. Unless the two values coincide, this is a nonempty
proper cyclic arc, with map $G(x)=\alpha x+\gamma$, $\gamma\ge0$.
Equation (MS.6) gives

```math
m=\alpha H+\gamma>H/(3\Lambda),\qquad
C:=H/m<3\Lambda<6.
\tag{MS.8}
```

If $H=m$, the conclusion $C=1<6$ is immediate. Thus the range estimate does
not require the canonical root to be the numerical minimum and does not
assume native integrality.

For an explicit upper and lower scale, expand the affine offset of a full
rotation. Each odd branch contributes $1/2$, subsequently multiplied by the
homogeneous multiplier of the suffix following that branch. Every such
suffix is a proper cyclic factor, so (MS.6) gives

```math
\frac{u}{6\Lambda}<\beta<\frac{3u}{2}.
```

Dividing by $1-\Lambda^{-1}$ yields, at every profile state,

```math
\frac{u}{6(\Lambda-1)}<X_j
<\frac{3u\Lambda}{2(\Lambda-1)}.
\tag{MS.9}
```

The pairwise ratio bound (MS.8) is sharper than the ratio obtained by
dividing the two unrelated extrema in (MS.9). Both estimates are proved on
the same reference profile.

## 3. The exact polynomial-height license

Fix any $\sigma>0$ once and put $\nu=4.1163051+\sigma$. The adopted
SRRP.LG states that there is one constant $c_{\mathrm W}\in(0,1]$ with

```math
|n\ln2-u\ln3|\ge c_{\mathrm W}(n+1)^{-\nu}
\quad(n\ge1,\ 0\le u\le n).
\tag{MS.10}
```

This is the global constant-adjusted absolute-value statement. Its source
derives it from the eventual Wu–Wang result and a finite-small-pair minimum.
Here $\mathcal L>0$ by (MS.1), so

```math
\Lambda-1\ge\ln\Lambda=\mathcal L
\ge c_{\mathrm W}(n+1)^{-\nu}.
```

Use $\Lambda<2$ in (MS.9) to obtain

```math
H<\frac{3u}{\Lambda-1}
\le\frac{3u}{c_{\mathrm W}}(n+1)^\nu
=:A_{n,u}.
\tag{MS.11}
```

Thus $H=O(n^{\nu+1})$ uniformly on the selected rows, while $C<6$.
Neither $c_{\mathrm W}$ nor an onset is evaluated here. This is an
asymptotic license already adopted in SRRP, not a newly verified numerical
constant or a basin/period/future-peak import.

## 4. The stronger direct height estimate from complementary arcs

Let $W$ be any labeled permutation of contiguous pieces of $V$, and let $s$
be the number of broken original adjacencies in that description. A nonempty
proper cyclic arc of $W$, of length $k$ and odd count $a$, contains some $r$
broken joins INTERNALLY. Split there. It consists of $r+1$ nonempty
reference-contiguous factors, each with count discrepancy of absolute value
less than one by (MS.5). Therefore

```math
\left|a-\frac{ku}{n}\right|<r+1.
```

The complementary arc has opposite discrepancy because $W$ has the same
total length and weight as $V$. It contains at most $s-r$ internal broken
joins, so it gives the simultaneous bound

```math
\left|a-\frac{ku}{n}\right|<s-r+1.
```

A broken join at either of the two arc/complement boundaries is internal to
neither arc. This only reduces the complement's actual internal count and
does not invalidate the upper bound $s-r$.

Consequently, with $d_s:=\lfloor s/2\rfloor+1$,

```math
\left|a-\frac{ku}{n}\right|
<\min\{r+1,s-r+1\}\le d_s,
\qquad
3^a/2^k<3^{d_s}.
\tag{MS.12}
```

The empty factor has multiplier one and satisfies the latter strict bound
as well. Every affine suffix multiplier contributing to the full-word offset
is thus smaller than $3^{d_s}$. There are $u$ additive contributions of
$1/2$, so at EVERY cyclic phase of the new rational fixed profile,

```math
Y<\frac{u\,3^{d_s}}{2(1-\Lambda^{-1})}
=\frac{u\Lambda\,3^{d_s}}{2(\Lambda-1)}
<\frac{u\,3^{d_s}}{\mathcal L}
\le\frac{u}{c_{\mathrm W}}(n+1)^\nu 3^{d_s}.
\tag{MS.13}
```

This is a direct balanced-word estimate. It does not need the convex
profile-transport lemma. The argument therefore supplies an elementary
alternative and absorbs the weaker uniform bound
$A_{n,u}6^{\lfloor s/2\rfloor}$ for this mechanical family.
The exact-$K$ estimate can still be much stronger on a particular
permutation: the direct estimate has discarded its actual reference endpoint
values and partial-product cancellations.

## 5. Finite seam-count inequality

Set

```math
A'_{n,u}:=\frac{u}{c_{\mathrm W}}(n+1)^\nu,\qquad
k_s:=\left\lceil\log_2 A'_{n,u}+d_s\lambda_3\right\rceil,
\qquad d_s=\lfloor s/2\rfloor+1.
\tag{MS.14}
```

Here $A'_{n,u}>1$, so $k_s\ge1$. If $k_s<n$, an ordinary integer fixed
point of $W$ would force all $n$ source states distinct and native, and
all below $2^{k_s}$ by (MS.13). Native parity cylinders then force
$p_W(k_s)=n$. But factor contamination and (MS.7) give

```math
p_W(k_s)\le p_V(k_s)+s(k_s-1)
=(s+1)k_s+1-s.
```

Therefore the following is a necessary finite inequality:

```math
\boxed{
\text{integer fixed point and }k_s<n
\quad\Longrightarrow\quad
n\le(s+1)k_s+1-s.}
\tag{MS.15}
```

Its failure excludes the given repair class. This is a conjunction of
the same repaired word's height and its preserved reference factors; it does
not assign a low height to one word and a simple factor language to another.

## 6. Square-root consequence, including the $k_s\ge n$ case

Put

```math
c_3:=\tfrac12\lambda_3,\qquad
B_3(n):=(\nu+1)\log_2(n+1)+\log_2(1/c_{\mathrm W})+\lambda_3.
\tag{MS.16}
```

Since $u\le n$, (MS.14) implies

```math
k_s\le c_3s+B_3(n)+1.
\tag{MS.17}
```

There are two cases; the factor estimate is never silently used outside its
stated range.

1. If $k_s\ge n$, (MS.17) gives
   $s\ge(n-B_3(n)-1)/c_3$. This is a linear lower bound for sufficiently
   large $n$, so it already exceeds the desired square-root scale.
2. If $k_s<n$, substitute (MS.17) into (MS.15) to get

   ```math
   n\le c_3s^2+(B_3(n)+c_3)s+B_3(n)+2.
   \tag{MS.18}
   ```

Because $B_3(n)=O(\log n)$, solving the quadratic in the second case gives

```math
\boxed{
s\ge\sqrt{\frac{2n}{\lambda_3}}-O_{\sigma,c_{\mathrm W}}(\log n).}
\tag{MS.19}
```

The first case satisfies the same eventual lower bound. Equivalently, along
any sequence of such integer repairs with $n\to\infty$,

```math
\liminf\frac{s}{\sqrt n}\ge\sqrt{\frac2{\log_2 3}}.
\tag{MS.20}
```

These constants are not asserted sharp. A direct way to check the limit is
to take any subsequence on which $s/\sqrt n$ stays bounded. Then $k_s<n$
eventually, and dividing (MS.18) by $n$ makes every term except
$c_3s^2/n$ vanish. On a subsequence along which $s/\sqrt n$ tends to
infinity, the claimed lower limit is automatic.

If $t$ successive arbitrary interval exchanges produce the word, then
$s\le4t$, and hence

```math
t\ge\frac14\sqrt{\frac{2n}{\lambda_3}}
-O_{\sigma,c_{\mathrm W}}(\log n).
\tag{MS.21}
```

This applies to any supplied exchange history. Minimizing over histories or
over labeled piece descriptions preserves the lower bounds, since every
description was covered. Arbitrary fixed-weight words have such descriptions
by cutting into individual labeled bits; no word-class coverage assumption is
being imported beyond the specified row and integer fixed-point condition.

## 7. General-family and truncation qualification

The generic transport argument works for a family of positive rational cyclic
reference profiles whose fixed-signature rearrangements, if integral, have
least native period $n$. Coprime counts $\gcd(n,u)=1$ suffice for the latter
condition. Suppose the family has fixed constants $a_0,b_0,A,d$ and $C_0>1$
with

```math
p_V(k)\le a_0k+b_0\ (1\le k<n),\qquad
H\le A n^d,\qquad H/m\le C_0.
```

At $k=\max\{1,\lceil\log_2H+\lfloor s/2\rfloor\log_2C_0\rceil\}$,
the finite necessary inequality is

```math
n\le(s+a_0)k+b_0-s
\tag{MS.22}
```

whenever $k<n$. The same two-case argument gives $s=\Omega(\sqrt n)$;
the polynomial and factor constants must be fixed across the family.

If the factor estimate is known only through a cutoff $L_n<n$, it is
essential to require the chosen $k\le L_n$. The case $k>L_n$ cannot
simply be dropped. A linear cutoff $L_n\ge\epsilon n$ with fixed
$\epsilon>0$ makes that case force $s=\Omega(n)$, so the preceding
argument survives. More generally a positive multiple of $\sqrt n$ is
enough for some square-root lower bound, but the leading constant must be
checked against that cutoff. A fixed or too-short cutoff supplies no such
uniform consequence by itself. The mechanical family above has the full
range $1\le k<n$, so no truncation debt remains in (MS.19). For that
family the stronger complementary-arc proof, not this generic $C_0$-based
argument, supplies the principal constant.

## 8. Comparison and limits

The exact reference mechanisms and source versions actually read are:

| Source | Blob | Scope retained |
|---|---|---|
| `docs/research/integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md`, RWZ-R31a/b/e, RWZ-R32 | `697a98dcd882bb78991d0fd5e1029f5b414854f8` | $p_V(k)=k+1$ is already proved on every positive coprime row. Localized-edit contamination and conditional maximal-factor transfer are also prior. The displayed-row dispersion theorem has its own affine-identity/maximal-factor premise; it is not silently imported on this whole family. RWZ-R32 keeps exact absolute-phase factor fibers and warns that phase-blind counting has a sharpness boundary. |
| `docs/research/integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md`, CBR-R29/R33 | `c8b439268b28532b0843a965a56ac94837ab9100` | Native factor separation at a controlled state scale and clean-window repair-support lower bounds are prior. No claim is made that the present seam parameter dominates all previous height, support, or deficit parameters. |
| `docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md`, Imported logarithmic separation, SRRP.LG | `f36eecf763d32991081097ee330fc9e7aaafc5e5` | Global constant-adjusted absolute lower bound with fixed $\sigma>0$, $\nu=4.1163051+\sigma$, and unevaluated $c_{\mathrm W}>0$. No coefficient-one uniform finite onset is assumed. |

The present parameter counts disrupted reference adjacencies under piece
permutation. It is neither Hamming distance, support size, edit-span width,
bridge area, nor the number of mechanical factor types by itself. A few
reordered long pieces can change many bit positions and cover the entire
cyclic support; conversely many cuts may leave the word or numerical seams
unchanged. The proof is valid for the selected labeled description and makes
no unjustified equivalence among these metrics.

The candidate extraction is that a balanced reference's piece permutation
has peak at most polynomial in $n$ times $3^{\lfloor s/2\rfloor+1}$.
Native factor injectivity then applies at depth $O(s+\log n)$, while only
$O(sk)$ factor occurrences are contaminated. This gives the square-root
inequality by an elementary composition of existing mechanisms and the
specific broken-seam bookkeeping. It does not establish that the exponent
$1/2$ or a new independent obstruction was discovered here. In particular
the uniform square-root conclusion does not require the new convex transport
law: the direct balanced-discrepancy alternative above is stronger than its
coarse $C<6$ specialization. The exact endpoint-specific transport result has
a different, finer information boundary and remains available.

This source comparison is not an external novelty certificate; a named prior
theorem in another complexity parameter might imply or strengthen particular
specializations and requires an explicit comparison before any novelty claim.

The row restriction $0<\varepsilon_{n,u}<1$ is essential to the displayed
uniform constants. The conclusion has no evaluated onset on the moderate row,
does not prove a positive-density repair requirement, does not construct an
integer cycle, and supplies no all-time precision or unrestricted recovery
bound. Independent semantic review accepts this family composition with the
hypotheses and attribution boundaries recorded above.

### Targeted external-license verification

The adopted SRRP.LG import agrees with Qiang Wu and Lihong Wang,
*On the irrationality measure of log 3*, Journal of Number Theory 142
(2014), 264–273, Theorem 1, §1,
[DOI](https://doi.org/10.1016/j.jnt.2014.03.007).
The author and prior-audit task inspected the publisher's theorem text returned
through web search on 2026-11-13; direct publisher opening returned HTTP 403.
The source's absolute form and coefficient height permit the substitution
already recorded in SRRP.LG. No new audit of the published proof, numerical
onset evaluation or additional logarithmic-form theorem is claimed.

The exact external predecessor for the present seam-count specialization
remains unresolved. Mechanical discrepancy, logarithmic separation and native
factor uniqueness are credited mechanisms. The square-root exponent itself is
not presented as an externally new general obstruction.
