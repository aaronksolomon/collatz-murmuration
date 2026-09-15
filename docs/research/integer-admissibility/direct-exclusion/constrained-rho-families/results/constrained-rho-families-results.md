# Constrained Word–$\rho$ Families — Results And Problem Space

Date: 2026-08-02
Status: active standalone results file; established claims are labeled below

Namespace: canonical external result codes are `CRF-F1`--`CRF-F8`, including
the decimal refinement `CRF-F7.1`, and `CRF-R1`--`CRF-R54` (with no
`CRF-R27`). The former bare codes `F*` and `R*` remain legacy aliases for
historical packets, ledgers, and snapshots.

Notation repair (2026-07-17): the odd-step zero-gap word is now
$\boldsymbol\gamma=(\gamma_i)_i$, and its minimum rooted numerator is
$\rho_{\min}([\boldsymbol\gamma])$. Earlier work ledgers and archived packets
use $g=(g_i)_i$ and $R(g)$ for the same objects. The symbols $g_j$ and $R_j$
are reserved in current IA documents for the closure gap and cylinder residue.

This document defines the canonical AB-rooted $\rho$ problem and records its
proved infrastructure.  It is an Integer Admissibility (IA) program: the
primary target is the arithmetic spectrum of constrained word families, not
the full $\rho$ local-ladder theorem.

## 1. Gap Words, Roots, And Translation Numerators

Let

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1})\in\mathbb Z_{\ge0}^u,
\qquad
z=\sum_i \gamma_i,
\qquad
n=u+z,
```

encode the numbers of zero steps following the successive odd steps of a
cyclic parity word.  Throughout the positive-denominator problem,

```math
D=2^n-3^u>0.
```

For a chosen odd-step root $i$, let $F_i(\boldsymbol\gamma)$ be the translation numerator and
$P_i(t)$ the accumulated zero count across the first $t$ odd steps.  Then

```math
F_i(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
```

and adjacent odd-step roots satisfy

```math
2^{\gamma_i+1}F_{i+1}=3F_i+D.
```

The rotation-invariant local-ladder quantity is

```math
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma).
```

This program instead uses one canonical AB-floor root for its primary
arithmetic coordinate.

## 2. Imported Classical And Repository Foundations

### CRF-F1 — Lagarias rational-cycle theorem

**Status: Imported proved theorem.**  For every parity vector with $D\ne0$,
there is a unique associated rational cycle, and a rooted coordinate is the
corresponding numerator divided by $D$.  The reduced denominator is
$D/\gcd(D,F_i)$.

Source: Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$
problem,” *Acta Arithmetica* **56**(1) (1990), 33–53, Theorem 2.1 and
equation (2.1), printed p. 36, with its denominator discussion;
[DOI](https://doi.org/10.4064/aa-56-1-33-53),
[publisher record and download](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem),
[EuDML record and full text](https://eudml.org/doc/206298).
See also
[`../../cycle-bounds/cycle-bounds-results.md`](../../../../cycle-bounds/cycle-bounds-results.md).

### CRF-F2 — Integer-cycle criterion and rotation invariance

**Status: Imported proved result.**  A cyclic word realizes its associated
positive integer cycle exactly when its rational cycle coordinates are
integral with the prescribed parities.  In the gap-word formulation,

```math
D\mid F_i
\text{ at one root}
\quad\Longleftrightarrow\quad
D\mid F_j
\text{ at every root }j.
```

Indeed, $D$ is odd and the adjacent-root recurrence propagates divisibility.
Every $F_j$ is odd; after division by $D$ the recurrence gives

```math
3x_i+1=2^{\gamma_i+1}x_{i+1},
```

with $x_{i+1}$ odd, so $v_2(3x_i+1)=\gamma_i+1$.  One-root divisibility therefore
supplies the complete parity realization, not only a necessary test.  This is
the gap-root form of the classical Lagarias criterion already indexed in
[`../../theory-result-index.md`](../../../../theory-result-index.md).

### CRF-F3 — Cyclic Smith normal form

**Status: Repository proved theorem.**  For the sparse cyclic parity matrix
$A_b$,

```math
\operatorname{SNF}(A_b)
=
\operatorname{diag}(1,\ldots,1,|D|).
```

Thus

```math
\mathbb Z^n/A_b\mathbb Z^n\cong\mathbb Z/|D|\mathbb Z,
```

and $D\mid F_i$ is the complete integer-lattice obstruction.  This is an
independent repository rederivation of the single cyclic denominator
obstruction, not a new obstruction beyond CRF-F1–CRF-F2.  Source:
[`../../cycle-bounds/cycle-bounds-results.md`](../../../../cycle-bounds/cycle-bounds-results.md).

### CRF-F4 — Canonical AB-floor root

**Status: Imported repository result.**  Let the centered gap walk be rooted
at a cyclic maximum.  Every maximum-walk root $r$ obeys

```math
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor
\qquad(0\le t\le u).
```

When there are several such roots, use the deterministic tie-break

```math
r_{\mathrm{AB}}(\boldsymbol\gamma)
\in
\arg\min_{S_i=\max S}F_i.
```

Any fixed maximum-root tie-break is arithmetically lossless by CRF-F2; this choice
maximizes visible canonical rooted AB loss within the upper plateau.

### CRF-F5 — Mechanical trough identity

**Status: Imported proved repository result.**  Let

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor
```

be the lower-mechanical gap word.  At its displayed root,
$P(t)=\lfloor tz/u\rfloor$, so its rooted numerator is $M_{u,z}$.  The
mechanical equality case in the AB minimax proof shows that this root is a
trough of the AB necklace.  Therefore

```math
M_{u,z}=\rho_{\min}([\boldsymbol\gamma_{\mathrm{AB}}])=\rho_{\min}(w_A),
\qquad
m_A=\frac{M_{u,z}}D.
```

Source: [`../../ab-minimax/ab-minimax-results.md`](../../../../ab-minimax/ab-minimax-results.md),
Lemma 5 and Proposition 6, together with the odd-step gap representation in
Section 1 above.

### CRF-F6 — Minimal-cycle primitive reduction

**Status: Proved.**  The parity necklace of a cycle written with its least
positive period is primitive.

**Proof.**  Suppose a rooted period word were $w=v^k$ with $k>1$.  Write the
affine branch composition for $v$ as $T_v(x)=ax+b$, where
$a=3^{|v|_1}/2^{|v|}\ne1$.  The unique fixed point of $T_v^k$ is also the
unique fixed point of $T_v$, since

```math
T_v^k(x)-x=(a^k-1)(x-x_v),
```

where $x_v$ is the fixed point of $T_v$.  The orbit encoded by $w$ therefore
closes already after $v$, contradicting least period. $\square$

Consequently a hypothetical nontrivial cycle may be studied through primitive
necklaces without loss.  Singleton primitivity is established separately in
CRF-R12 below.

### CRF-F7 — Zero-bridge cycle exclusion

**Status: Proved from CRF-F5–CRF-F6 and the imported Knight no-high-cycle theorem.**
The zero bridge $L=0$ cannot be the least-period parity necklace of a
nontrivial positive integer cycle.

**Proof.**  For $L=0$, the $t$-th one-position of the rooted parity word is

```math
t+\left\lfloor\frac{tz}{u}\right\rfloor
=
\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad 0\le t<u.
```

Put $d=\gcd(n,u)=\gcd(u,z)$.  If $d=1$, this is exactly the upper-Christoffel
high-cycle parity vector excluded by Knight's theorem for a nontrivial cycle.
If $d>1$, its
mechanical increment word has period $u/d$, so the parity necklace is a
$d$-fold repetition and is imprimitive.  That contradicts CRF-F6 for a cycle
written with its least positive period.  Thus neither case can realize a
least-period nontrivial positive integer cycle. $\square$

This exclusion is independent of the unfinished canonical ABC parent-anchor
proof.  The latter remains a potentially reusable obstruction module, but it
is not needed to close the rank-zero bridge family.

### CRF-F7.1 — All-row zero-bridge cycle exclusion

**Status: Proved from CRF-F6--CRF-F7 and affine fixed-point reduction.** For
every row

```math
1\le u<n,
\qquad
D=2^n-3^u>0,
```

the zero bridge $L=0$ encodes no nontrivial positive integer cycle. No
least-period hypothesis is imposed on the displayed row or word.

*By CRF-F6--CRF-F7 and affine reduction to the primitive coprime row.*

**Proof.** Put $d=\gcd(n,u)$ and

```math
n=dn_0,
\qquad
u=du_0.
```

The zero-bridge one-positions satisfy

```math
\left\lfloor\frac{tn}{u}\right\rfloor
=
jn_0+\left\lfloor\frac{sn_0}{u_0}\right\rfloor
\qquad
(t=ju_0+s,\ 0\le s<u_0),
```

so its parity word is $w_0=v^d$, where $v$ is the coprime-row zero word for
$(n_0,u_0)$. Write its affine branch composition as
$T_v(x)=ax+b$. Since $D>0$,

```math
a=\frac{3^{u_0}}{2^{n_0}}<1.
```

Thus $T_v$ and $T_v^d$ have the same unique fixed point. If $w_0$ encoded a
positive integer cycle, then $v$ would encode the same cycle. Because
$\gcd(n_0,u_0)=1$, the word $v$ is primitive. If the encoded orbit closed
earlier, its parity word would make $v$ a proper power, so $v$ is the
least-period representation. CRF-F7 excludes a nontrivial positive cycle
with zero bridge at least period. Therefore $w_0$ cannot encode one. $\square$

The manuscript's boundary-character derivation supplies an alternative proof
of this canonical theorem. The theorem above records the smaller dependency
path and supersedes the least-period scope restriction of CRF-F7 for
downstream use.

### CRF-F8 — Explicit canonical-root low entry and singleton suffix

**Status: Proved from CRF-R1, CRF-F5, and the imported SP-R1--SP-R5 and SP-R9
low-entry chain in
[`selector-phase-results.md`](../../selector-phase/results/selector-phase-results.md).**
Fix $\alpha>0$ and an integer cap function $B(n)$ satisfying

```math
\alpha n\le B(n)\le n
```

for all sufficiently large $n$. Then there is $n_0(\alpha)$ such that every
positive integer-cycle candidate of length $n\ge n_0(\alpha)$, represented at
its canonical maximum-walk AB-floor root $r_{\mathrm{AB}}$, satisfies

```math
0<X_{r_{\mathrm{AB}}}
=\frac{F_{r_{\mathrm{AB}}}}D
=R_{r_{\mathrm{AB}}}<2^{B(n)},
```

where $R_{r_{\mathrm{AB}}}\in[0,2^n)$ is the parity-cylinder residue at that
same root. Consequently its triangular address has the aligned zero tail

```math
\ell_t(r_{\mathrm{AB}})=0
\qquad(B(n)\le t<n).
```

If additionally $0<\alpha<1/3$, $N=n-C(n)$, and

```math
3B(n)+C(n)<n,
```

then the suffix $s=w_B\cdots w_{N-1}$ has length
$N-B(n)>2B(n)$ and its integer-shadow entrance is pinned to the unique suffix
residue:

```math
y_B=r_2(s).
```

In particular, the concrete choice

```math
B(n)=\left\lceil\frac n4\right\rceil,
\qquad C(n)=0,
```

satisfies $3B(n)<n$ for every $n\ge13$. The explicit two-logarithm estimate
used below supplies the stronger numerical onset $n\ge505$. Thus every cycle
candidate in that range has canonical-root coordinates obeying

```math
0<X_{r_{\mathrm{AB}}}<2^{\lceil n/4\rceil},
\qquad
\ell_t(r_{\mathrm{AB}})=0
\quad(\lceil n/4\rceil\le t<n),
```

and, in coordinates rooted at $r_{\mathrm{AB}}$,

```math
X_B=y_B=r_2(w_B\cdots w_{n-1}).
```

**Proof.**  CRF-R1 and CRF-F5 give

```math
F_{r_{\mathrm{AB}}}
=M_{u,z}-\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\le M_{u,z},
```

so $X_{r_{\mathrm{AB}}}\le m_A$. SP-R9 proves
$m_A<2^{B(n)}$ for all $n\ge n_0(\alpha)$. For an integer-cycle candidate,
$X_{r_{\mathrm{AB}}}$ is a positive integer in the parity cylinder at the
canonical root. Since $X_{r_{\mathrm{AB}}}<2^{B(n)}\le2^n$, it must equal the
least cylinder residue $R_{r_{\mathrm{AB}}}$. SP-R1 gives the zero-address tail.
The displayed inequality $3B+C<n$ is exactly $N-B>2B$, so SP-R3 gives the
suffix-singleton conclusion. Since $X_{r_{\mathrm{AB}}}=R_{r_{\mathrm{AB}}}$,
SP-R4--SP-R5 have zero lift and give $X_B=q_B$ throughout the aligned suffix.
$\square$

This closes the root-alignment issue: low entry need not be transported from
the minimum-coordinate root to the canonical bridge root. It also has an
explicit onset. Put $\mathcal L_{n,u}=n\log2-u\log3>0$. The imported Rhin
two-logarithm estimate gives

```math
\mathcal L_{n,u}>\exp[-13.3(0.46057+\log u)].
```

Since $2^{n/u}/3=e^{\mathcal L_{n,u}/u}$, the direct AB envelope and
$e^x-1>x$ give

```math
m_A
\le\frac1{3(e^{\mathcal L_{n,u}/u}-1)}
<\frac{u}{3\mathcal L_{n,u}}
<
\frac{e^{13.3\cdot0.46057}}
{3(\log_2 3)^{14.3}}n^{14.3}
<0.211n^{14.3},
```

Hence a sufficient explicit condition for a cap $B(n)\ge\alpha n$ is

```math
0.211n^{14.3}<2^{\alpha n}.
```

Here the sharper constant uses $u<n/\log_2 3$, which follows from $D>0$.
For the quarter cap, the function
$n/4-\log_2(0.211)-14.3\log_2n$ is positive at $505$ and increasing
thereafter. Thus CRF-F8 and its CRF-R18 uses have the explicit sufficient onset
$n=505$ for this cap.

## 3. Exact Canonical Floor-Loss Coordinates

Define

```math
L_t
=
\left\lfloor\frac{tz}{u}\right\rfloor-P_{r_{\mathrm{AB}}}(t)
\in\mathbb Z_{\ge0},
\qquad
L_0=L_u=0,
```

and the mechanical weights and endpoint

```math
\omega_t=2^{t+\lfloor tz/u\rfloor}3^{u-1-t},
\qquad
M_{u,z}=\sum_{t=0}^{u-1}\omega_t.
```

### CRF-R1 — Exact rooted defect formula

**Status: Proved.**

```math
F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
```

and the canonical rooted AB loss is

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
:=
M_{u,z}-F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)
=
\sum_{t=0}^{u-1}\omega_t\left(1-2^{-L_t}\right).
```

**Proof.** Substitute
$P_{r_{\mathrm{AB}}}(t)=\lfloor tz/u\rfloor-L_t$ into the rooted numerator
formula term by term.

### CRF-R2 — Separable discrete convexity

**Status: Proved.**  The rooted value is separable discrete convex in the
formal defect heights:

```math
\Delta^2\left(\omega_t2^{-k}\right)=\omega_t2^{-k-2}>0.
```

Equivalently, $\Delta_{\mathrm{AB}}^{\mathrm{root}}$ is separable discrete concave with
marginal loss

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L+e_t)
-\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\omega_t2^{-L_t-1}.
```

This is a convexity statement in the canonical defect coordinates, not
M-concavity of $R$ on rooted gap vectors.  Legal bridges remain constrained
by their word origin.

### CRF-R3 — Weighted support bounds

**Status: Proved.**  If $L_t\ge h$ on a phase set $I$, then

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
\ge
\left(1-2^{-h}\right)\sum_{t\in I}\omega_t.
```

In particular, positive support costs at least
$\frac12\sum_{L_t>0}\omega_t$.  With $B=3^{u-1}$ and
$\Lambda_{n,u}=2^{u+z}/3^u$,

```math
\frac{\omega_t}{B}
=
\Lambda_{n,u}^{t/u}2^{-\{tz/u\}},
\qquad
\frac12\Lambda_{n,u}^{t/u}<\frac{\omega_t}{B}\le\Lambda_{n,u}^{t/u}.
```

### CRF-R4 — Exact rooted-loss congruence

**Status: Proved from CRF-F2 and CRF-R1.**  Integer admissibility of the necklace is
equivalent to

```math
D\mid F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)
\quad\Longleftrightarrow\quad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)\equiv M_{u,z}\pmod D.
```

Because both $D$ and $F_{r_{\mathrm{AB}}}$ are odd, the quotient is odd and
the sharper equivalent form is

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
\equiv
M_{u,z}-D
\pmod{2D}.
```

Positive canonical rooted AB loss alone is not an exclusion.  The arithmetic question is
whether a legal canonical loss can attain this one residue class.

### CRF-R5 — Injectivity of canonical rooted AB loss

**Status: Proved from the Lagarias rational-cycle framework.**  At fixed
$(n,u)$, the map from canonically rooted words to
$\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)$ is injective.

**Proof.**  The loss determines

```math
F_r=M_{u,z}-\Delta_{\mathrm{AB}}^{\mathrm{root}},
```

and hence the rational starting coordinate $x=F_r/D$.  The rational Collatz
map has a deterministic parity itinerary, so $x$ determines the full rooted
parity word and therefore its rooted gap word.  Canonicalization then
determines the necklace.  Thus equal canonical losses cannot arise from two
different canonical rooted words in the same row.

This result makes the loss spectrum a lossless encoding, not a quotient by
value collisions.  Useful compression must come from parameterized family
formulas, recurrences, or residue structure.

### CRF-R6 — Exact legal maximum-rooted bridge language

**Status: Proved.**  Define the mechanical increments

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

The bridge and rooted gap word determine one another by

```math
\boxed{\gamma_t=a_t+L_t-L_{t+1}.}
```

More precisely, a height array is the bridge of a legal maximum-walk rooted
gap word exactly when

```math
L_0=L_u=0,
\qquad
L_t\in\mathbb Z_{\ge0},
\qquad
L_{t+1}\le L_t+a_t.
```

**Proof.**  From $P(t)=\lfloor tz/u\rfloor-L_t$, take first differences to
obtain the boxed inverse.  The displayed step inequality is exactly $\gamma_t\ge0$,
and telescoping gives $\sum_t\gamma_t=\sum_ta_t=z$.  Conversely these facts recover
a nonnegative gap word and its prefix sums.  Nonnegativity of $L$ says
$P(t)\le\lfloor tz/u\rfloor$, equivalently the centered prefix walk never
rises above its value at the chosen root, so the root is a cyclic maximum.
$\square$

In the IA AB strip, $0<z/u\le1$, hence $a_t\in\{0,1\}$.  Legal bridges are
nonnegative Sturmian-clock excursions: they cannot rise at a zero phase, may
rise by at most one at a one phase, and may make an arbitrary downward jump
consistent with nonnegative gaps.  This theorem does not impose primitivity or
the canonical minimum-$F$ tie-break among several maximum roots.

### CRF-R6a — Unique coprime maximum root

**Status: Proved from CRF-R6 and the coprime cycle lemma.** Let
$\boldsymbol\gamma=(\gamma_t)_{t\in\mathbb Z/u\mathbb Z}$ be a cyclic
nonnegative gap word of total weight $z$ with $\gcd(u,z)=1$. Exactly one
odd-rooted rotation satisfies

```math
\sum_{i=0}^{t-1}\gamma_i
\le
\left\lfloor\frac{tz}{u}\right\rfloor
\qquad(0\le t\le u).
```

Thus, on a coprime row, cyclic gap words of weight $z$ are in bijection with
legal bridges after the unique maximum-walk odd rooting.

**Proof.** For any provisional root put

```math
P(t)=\sum_{i=0}^{t-1}\gamma_i,
\qquad
C_t=uP(t)-tz.
```

If $C_i=C_j$ with $0\le i<j<u$, then
$u(P(j)-P(i))=(j-i)z$. Coprimality gives $u\mid j-i$, a contradiction.
Hence the $C_t$ are pairwise distinct and have a unique maximum at an index
$s$. After rotation to $s$, periodic extension of $P$ gives

```math
uP_s(t)-tz=C_{s+t}-C_s<0
\qquad(1\le t<u).
```

Since $tz/u$ is nonintegral for every proper prefix, this is the displayed
floor inequality. Conversely, any root satisfying that inequality is a
strict maximum of the $C_t$ and therefore equals $s$. CRF-R6 supplies the
unique legal bridge and its inverse gap word. $\square$

### CRF-R7 — Universal isolation and support walls

**Status: Proved from CRF-R1 and CRF-R3.**  Put

```math
B=3^{u-1},
\qquad
\Lambda_{n,u}=\frac{2^n}{3^u}>1.
```

Then

```math
\frac{\omega_t}{B}
=\Lambda_{n,u}^{t/u}2^{-\{tz/u\}}
>\frac12.
```

If $L\ne0$, at least one phase contributes
$\omega_t(1-2^{-L_t})\ge \omega_t/2>B/4$.  Consequently

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)>\frac B4,
\qquad
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}D
>\frac{1}{12(\Lambda_{n,u}-1)}.
}
```

More generally, if $s=|\{t:L_t>0\}|$, then

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)>\frac{sB}{4},
\qquad
s<12(\Lambda_{n,u}-1)\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}D.
}
```

In the binary-increment strip, reaching height $H$ requires at least $H$
unit rises, and every positive excursion requires a distinct rise.  Hence both
maximum height and excursion count are at most $s$.

By CRF-F5 and $\rho_{\min}([\boldsymbol\gamma])\le F_r(\boldsymbol\gamma)$,

```math
m_A-m(\boldsymbol\gamma)
=\frac{M_{u,z}-\rho_{\min}([\boldsymbol\gamma])}D
\ge\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}D.
```

Thus if $\Lambda_{n,u}-1<1/12$, every non-AB necklace lies more than one integer
unit below $m_A$; in particular the exact AB floor-preserving window contains
only the AB mechanical necklace.

### CRF-R8 — Exact laminar interval-token decomposition

**Status: Proved.**  Expanding each dyadic height contribution gives

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.
}
```

**Proof.**  Substitute
$1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$ into CRF-R1 and interchange the finite sums.
$\square$

Because $L_0=L_u=0$, every level set $\{t:L_t\ge h\}$ is a disjoint union of
ordinary intervals $[p,q)$.  For a unit interval $L=\mathbf 1_{[p,q)}$, CRF-R6
shows that the mechanical gaps change only at the two boundaries:

```math
\gamma_{p-1}-a_{p-1}=-1,
\qquad
\gamma_{q-1}-a_{q-1}=+1.
```

Therefore every legal bridge is a legal laminar family of directed zero
transfers, and its loss is the exact additive syndrome of interval tokens with
weights

```math
2^{-h}\sum_{t\in[p,q)}\omega_t.
```

The individual token weights are dyadic rationals; legality makes their total
the integral loss in CRF-R1.

### CRF-R9 — Unrestricted rooted rank-one minimum

**Status: Proved.**  Over all nonzero legal maximum-rooted bridges,

```math
\boxed{
\min_{L\ne0}\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\min_{\substack{1\le p<u\\a_{p-1}=1}}\frac{\omega_p}{2}.
}
```

**Proof.**  Let $p$ be the first positive phase of a nonzero legal bridge.
Then $L_{p-1}=0$, and CRF-R6 forces $L_p=1$ and $a_{p-1}=1$.  Its phase-$p$
contribution alone is at least $\omega_p/2$.  Conversely, for every phase with
$a_{p-1}=1$, the singleton bridge $L=e_p$ satisfies the CRF-R6 constraints and
has exact loss $\omega_p/2$.  Minimizing proves the claim. $\square$

Primitivity of every legal singleton is established separately in CRF-R12.  This
theorem does not assert that a minimizing singleton is the representative
selected by the canonical maximum-plateau tie-break; C2 certifies that
stronger statement only in its stated finite range.

### CRF-R10 — Scaling and band-depth laws

**Status: Proved from CRF-F5 and CRF-R7.**  Define

```math
S_u(\Lambda_{n,u})
=\sum_{t=0}^{u-1}\Lambda_{n,u}^{t/u}
=\frac{\Lambda_{n,u}-1}{\Lambda_{n,u}^{1/u}-1}.
```

The weight bounds give

```math
\frac B2S_u(\Lambda_{n,u})<M_{u,z}\le BS_u(\Lambda_{n,u}),
```

and CRF-F5 therefore gives

```math
\boxed{
\frac{1}{6(\Lambda_{n,u}^{1/u}-1)}
<m_A
\le
\frac{1}{3(\Lambda_{n,u}^{1/u}-1)}.
}
```

For the crude normalized wall $G_0=1/[12(\Lambda_{n,u}-1)]$,

```math
\boxed{
\frac{1}{4S_u(\Lambda_{n,u})}
\le\frac{G_0}{m_A}
<\frac{1}{2S_u(\Lambda_{n,u})}.
}
```

Thus $G_0/m_A\asymp1/u$ as $\Lambda_{n,u}\to1^+$.  The unrestricted wall is large
in absolute integer units near criticality but does not by itself span the
full interval from $m_A$ to a fixed verified-basin threshold.

For the admissible residue representative

```math
r_{u,z}=(M_{u,z}-D)\bmod 2D,
\qquad
\alpha_{u,z}=\frac{r_{u,z}}D,
```

every admissible loss has
$\Delta_{\mathrm{AB}}^{\mathrm{root}}/D=\alpha_{u,z}+2j$ for some
$j\in\mathbb Z_{\ge0}$.  CRF-R7 then gives the band-depth/support law

```math
\boxed{
s<12(\Lambda_{n,u}-1)(\alpha_{u,z}+2j).
}
```

This is a necessary complexity bound at each arithmetic band, not a claim
that any band is attained.

### CRF-R11 — Exact one-interval and two-token syndromes

**Status: Proved for legal maximum-rooted bridges.**  For
$1\le p<q\le u$, put

```math
W[p,q)=\sum_{t=p}^{q-1}\omega_t.
```

The unit-interval bridge $L=\mathbf 1_{[p,q)}$ is legal exactly when
$a_{p-1}=1$.  Its gap perturbation, loss, and integer-admissibility condition
are

```math
\gamma_{p-1}=a_{p-1}-1,
\qquad
\gamma_{q-1}=a_{q-1}+1,
```

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=\frac12W[p,q),
\qquad
W[p,q)\equiv2(M_{u,z}-D)\pmod{4D}.
```

The interval sum has the exact mechanical-factor form

```math
W[p,q)
=
2^{\lfloor pn/u\rfloor}3^{u-q}
\sum_{s=0}^{q-p-1}
2^{\lfloor(p+s)n/u\rfloor-\lfloor pn/u\rfloor}
3^{q-p-1-s}.
```

Define the **token rank** of a bridge to be the number of connected interval
components across all positive level sets in CRF-R8.  Every rank-two legal bridge
has exactly one of the following forms.

1. Two disjoint level-one intervals,
   $L=\mathbf1_{[p,q)}+\mathbf1_{[r,s)}$, where
   $1\le p<q<r<s\le u$ and $a_{p-1}=a_{r-1}=1$.  Then

   ```math
   \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
   =\frac12\bigl(W[p,q)+W[r,s)\bigr),
   ```

   and integer admissibility is equivalent to

   ```math
   W[p,q)+W[r,s)
   \equiv2(M_{u,z}-D)\pmod{4D}.
   ```

2. One level-two interval nested in a level-one interval,
   $L=\mathbf1_{[p,q)}+\mathbf1_{[r,s)}$, where
   $1\le p<r<s\le q\le u$ and $a_{p-1}=a_{r-1}=1$.  Then

   ```math
   \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
   =\frac12W[p,q)+\frac14W[r,s),
   ```

   and integer admissibility is equivalent to

   ```math
   2W[p,q)+W[r,s)
   \equiv4(M_{u,z}-D)\pmod{8D}.
   ```

**Proof.**  For a unit interval, every CRF-R6 step inequality is automatic except
the rise from $L_{p-1}=0$ to $L_p=1$, which is equivalent to $a_{p-1}=1$.
The inverse formula in CRF-R6 gives the two boundary perturbations, and CRF-R8 gives
the loss.  Multiplying the CRF-R4 congruence by two gives the modulus-$4D$
condition.  Factoring the displayed weights and using
$t+\lfloor tz/u\rfloor=\lfloor tn/u\rfloor$ proves the mechanical-factor
formula.

For token rank two, the two components are either distinct components of the
first level set or one component at each of the first two levels.  In the
first case they are strictly disjoint; touching intervals would be one
component.  In the second they are nested, and their left endpoints are
strictly separated because the binary-increment strip forbids a rise of two
in one step.  Conversely, the stated endpoint and rise conditions satisfy CRF-R6.
CRF-R8 gives the two loss formulas.  Multiplication of CRF-R4 by two or four gives the
stated integral congruences. $\square$

CRF-R11 classifies the unrestricted legal maximum-rooted families.  The canonical
maximum-plateau tie-break remains an additional filter; CRF-R12 closes
primitivity for the singleton subfamily only.  No syndrome is asserted to be
attainable merely because it meets its congruence.

### CRF-R12 — Every legal singleton bridge is primitive

**Status: Proved.**  If $L=e_p$ is a legal singleton bridge, then its rooted
gap word is primitive.  Consequently its cyclic parity word is primitive.

*By mechanical-word periodicity and the unique signed perturbation
$-e_{p-1}+e_p$.*

**Proof.**  Legality gives $a_{p-1}=1$, and CRF-R6 gives

```math
\boldsymbol\gamma-a=-e_{p-1}+e_p
```

with indices understood modulo $u$.  Put $d=\gcd(u,z)$,
$u=du_0$, and $z=dz_0$.  The mechanical increment word $a$ has period $u_0$.

Suppose $\boldsymbol\gamma$ had a nontrivial repetition number $k>1$.  Then $k$ divides both
the number $u$ of gap slots and their total sum $z$, hence $k\mid d$.  Its
period length $v=u/k$ is therefore a multiple of $u_0$, so $a$ is also
$v$-periodic.  It would follow that $\boldsymbol\gamma-a$ is $v$-periodic.  But a nonzero
$v$-periodic vector repeats each signed entry $k$ times, whereas
$-e_{p-1}+e_p$ contains exactly one $-1$ and one $+1$.  This is impossible.
Thus $\boldsymbol\gamma$ is primitive.  Repetition of a cyclic binary parity word would induce
the same repetition of its odd-step gap word, so the parity word is primitive
as well. $\square$

CRF-R12 removes primitivity from the rank-one refinement debt.  CRF-R13 next resolves
the fixed minimum-$F$ tie-break when a singleton necklace has more than one
maximum-walk root.

### CRF-R13 — Exact canonical rerooting of singleton bridges

**Status: Proved.**  Put $d=\gcd(u,z)$ and $u_0=u/d$.  If $L=e_p$ is a legal
singleton bridge at one maximum-walk root, then every maximum-walk rerooting
of its necklace is also a singleton.  Its possible singleton phases are

```math
\mathcal P_p
=
\{r:1\le r<u,\ r\equiv p\pmod{u_0}\}.
```

The canonical minimum-$F$ root is unique and has phase

```math
p^*=\max\mathcal P_p.
```

Thus canonical rerooting preserves the singleton family and moves its defect
to the final occurrence of its phase class in the primitive mechanical
period.

**Proof.**  At the displayed singleton root, let $P(i)$ be the gap prefix and
let $H_i=uP(i)-iz$ be the integer-scaled centered walk.  Since
$P(i)=\lfloor iz/u\rfloor-L_i$,

```math
H_i=-(iz\bmod u)-uL_i.
```

Hence another root $i$ is a maximum exactly when $u\mid iz$ and $L_i=0$.
The first condition is $u_0\mid i$; the second only removes $i=p$ when that
phase is a multiple of $u_0$.  The mechanical increment word has period
$u_0$, so rotation by any such $i$ preserves $a$ and sends
$-e_{p-1}+e_p$ to the adjacent defect for the singleton phase
$r=p-i\pmod u$.  This gives exactly $\mathcal P_p$.

For successive phases in this class, the weights satisfy

```math
\frac{\omega_{r+u_0}}{\omega_r}
=
\frac{2^{(u+z)/d}}{3^{u/d}}
>1,
```

where the final inequality is $D>0$.  At each maximum root,
$F=M_{u,z}-\omega_r/2$.  Minimizing $F$ therefore uniquely maximizes $r$,
which is $p^*$. $\square$

CRF-R13 closes the singleton plateau-selection debt.  It does not by itself prove
that the minimum positive canonical loss among all bridge families is a
singleton; that stronger canonical rank-one statement remains open outside
the certified range C2.

### C1 — Exact low-order canonical-loss census

**Status: Certified exhaustive computation for $2\le n\le12$.**  Across all
$43$ positive-$D$ rows in this range, the census contains $608$ gap
necklaces.  Every canonical bridge reconstructs its rooted word and every
weighted loss agrees with $M_{u,z}-F_r$.  There are six residue hits modulo
$2D$, all repetitions of the all-one gap word representing the trivial cycle;
there are no nontrivial hits.  The only primitive hit is the base word
$\boldsymbol\gamma=(1)$ at $(n,u,z)=(2,1,1)$.

The computation also confirms CRF-R5 on all $608$ records and finds one zero-loss
necklace in each row.  These finite facts are an implementation and
low-order structural audit, not an asymptotic cycle exclusion.  Artifacts:
[`working_data summary`](../../../../../../working_data/constrained_rho_families/canonical_floor_loss_n12_20260714.md),
[`necklace records`](../../../../../../working_data/constrained_rho_families/canonical_floor_loss_records_n12_20260714.csv),
and
[`row summaries`](../../../../../../working_data/constrained_rho_families/canonical_floor_loss_rows_n12_20260714.csv).

### C2 — Low-loss primitive template census through $n=18$

**Status: Certified exhaustive computation for $2\le n\le18$.**  The extended
canonical census covers $99$ positive-$D$ rows and $26{,}911$ necklaces.  Its
nine admissibility hits are all all-one repetitions of the trivial cycle; no
nontrivial hit occurs.

Among the $26$ IA AB-strip rows having a positive primitive loss, the minimum
positive primitive canonical loss is always realized by a single unit-spike
bridge

```math
L=e_p.
```

For this family,

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(e_p)
=
\frac{\omega_p}{2}
=
2^{p+\lfloor pz/u\rfloor-1}3^{u-1-p},
```

and the rooted gap word differs from the mechanical increments by the local
transfer $(-1,+1)$ across phase $p$.  More generally, every emitted bridge has
the exact factored loss

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
\sum_{t:L_t>0}
\left(2^{L_t}-1\right)
2^{t+\lfloor tz/u\rfloor-L_t}3^{u-1-t}.
```

For the five lowest positive primitive losses in each IA AB-strip row with
$n\ge12$, all $80/80$ bridges have binary height; $50/80$ are single unit
spikes and $60/80$ have one positive excursion.  The rank-one singleton
pattern and the template frequencies are finite-range certified facts, not
yet general minimizer theorems.  Artifacts:
[`extended census`](../../../../../../working_data/constrained_rho_families/canonical_floor_loss_n18_20260714.md),
[`low-loss summary`](../../../../../../working_data/constrained_rho_families/low_loss_templates_n18_20260714.md),
[`top-five records`](../../../../../../working_data/constrained_rho_families/low_loss_top5_n18_20260714.csv),
and
[`template families`](../../../../../../working_data/constrained_rho_families/low_loss_families_n18_20260714.csv).

## 4. Root Competition And Paired AB Defects

### CRF-R14 — Exact total-loss decomposition

**Status: Proved.**  Define the root-competition loss by

```math
\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
=F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)-\rho_{\min}([\boldsymbol\gamma])\ge0.
```

Although rotations are redundant for divisibility, they remain informative
for extremal structure.  There is an exact decomposition

```math
M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
+
\Delta_{\mathrm{rot}}(\boldsymbol\gamma).
```

The first term is visible canonical rooted AB loss; the second is root
competition.  The identity follows by adding and subtracting
$F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)$ and applying the definition of canonical rooted loss.
The arithmetic program needs only the canonical numerator, while cycle-facing
basin exclusion may use both nonnegative terms.

### CRF-R15 — Cycle-facing total-wall inequality

**Status: Proved necessary condition, conditional on the imported Barina
verification.**  If $\boldsymbol\gamma$ encodes a least-period nontrivial positive integer
cycle, every cycle coordinate is at least $2^{71}$, hence
$\rho_{\min}([\boldsymbol\gamma])/D\ge2^{71}$.  Since $M_{u,z}=Dm_A$, CRF-R14 gives

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
+\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
\le
D\left(m_A-2^{71}\right).
}
```

Thus violation of this inequality puts at least one rotation below the
verified basin even when canonical rooted loss alone does not span the full
width.

### CRF-R16 — Universal first-defect valuation

**Status: Proved for every nonzero legal maximum-rooted bridge.**  Let

```math
p=\min\{t:L_t>0\}.
```

Then legality forces $L_p=1$ and $a_{p-1}=1$, and the exact canonical rooted
loss satisfies

```math
\boxed{
v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\right)
=p+P(p)
=\left\lfloor\frac{pn}{u}\right\rfloor-1.
}
```

**Proof.**  Rewrite the exact loss formula using
$P(t)=\lfloor tz/u\rfloor-L_t$:

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=
\sum_{t:L_t>0}
(2^{L_t}-1)2^{t+P(t)}3^{u-1-t}.
```

Since $L_{p-1}=0$ and
$L_p\le L_{p-1}+a_{p-1}$ with $a_{p-1}\in\{0,1\}$, the first positive height
has $L_p=1$ and $a_{p-1}=1$. The exponents

```math
e_t=t+P(t)
```

are the successive one-bit positions of the rooted parity word and satisfy
$e_{t+1}-e_t=1+\gamma_t\ge1$. Hence the $t=p$ summand is the unique summand of least
$2$-adic valuation, so cancellation at that valuation is impossible. Finally,

```math
p+P(p)
=p+\left\lfloor\frac{pz}{u}\right\rfloor-1
=\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

$\square$

This theorem requires no singleton, interval, support, or token-rank
hypothesis.

### CRF-R17 — Exact arithmetic-band and first-loss-cylinder pinning

**Status: Proved from CRF-R4 and CRF-R16.**  Put

```math
r_{u,z}=(M_{u,z}-D)\bmod 2D=2r_0
```

with $0\le r_0<D$. Every admissible loss has

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=r_{u,z}+2jD
=2(r_0+jD),
\qquad j\in\mathbb Z_{\ge0}.
```

For first positive phase $p$, define

```math
e=\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

If $e\ge1$, let

```math
\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e}.
```

Then exact admissibility and the CRF-R16 valuation require

```math
\boxed{
j\equiv \eta_e^{\mathrm{band}}+2^{e-1}\pmod{2^e}.
}
```

The added $2^{e-1}$ selects valuation exactly $e-1$ for $r_0+jD$, rather
than divisibility by $2^e$.

**Proof.**  CRF-R16 and the factor $2$ in
$\Delta=2(r_0+jD)$ give
$v_2(r_0+jD)=e-1$. Since $D$ is odd, $j=\eta_e^{\mathrm{band}}$ is the unique class modulo
$2^e$ for which $r_0+jD$ is divisible by $2^e$. The other lift of its class
modulo $2^{e-1}$ is $\eta_e^{\mathrm{band}}+2^{e-1}$, and it has valuation exactly $e-1$.

In the IA AB strip, $p=1$ gives $e=0$, so the loss would be odd; CRF-R4 requires
every admissible loss to be even. Therefore

```math
\boxed{p=1\Longrightarrow\text{inadmissible}.}
```

The same result has an exact cylinder form. CRF-R16 gives

```math
F_{r_{\mathrm{AB}}}(L)\equiv M_{u,z}\pmod{2^e}.
```

For an integer candidate
$x=F_{r_{\mathrm{AB}}}(L)/D$, oddness of $D$ yields

```math
\boxed{
x\equiv D^{-1}M_{u,z}\pmod{2^e}.
}
```

Thus retention of the first $e$ AB bits places the candidate in the same
$2^e$-adic prefix cylinder as the mechanical word.

$\square$

The modulus $2^e$ does not by itself lower-bound the least nonnegative pinned
band representative. That representative may be small; its behavior along
continued-fraction or determinant rays remains a separate problem.

### CRF-R18 — Pinned-suffix prefix-completion identity

**Status: Proved, conditional only on the stated contact-cut and integer-cycle
hypotheses.** Let the mechanical word be cut at its $k$-th one-position

```math
B=b_k=\left\lfloor\frac{kn}{u}\right\rfloor,
\qquad 1\le k<u,
```

and suppose a legal bridge has returned permanently to zero at phase $k$.
Write the common suffix as $s$, the mechanical and candidate prefixes as
$a,v$, and

```math
\ell=n-B,
\qquad m=u-k,
\qquad A=\rho(a),
\qquad C=\rho(v),
\qquad S=\rho(s).
```

Then

```math
M=3^mA+2^BS,
\qquad F=3^mC+2^BS,
```

and hence

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}
=3^{u-k}K_B,
\qquad K_B=A-C.
}
```

Let $r_s=r_2(s)\in[0,2^\ell)$ be the unique suffix-cylinder residue. If the
candidate is an integer cycle, suffix closure pins its root to

```math
h_s=T_s(r_s)=\frac{3^m r_s+S}{2^\ell}.
```

The only prefix numerator that can enter that residue and close through $s$
is

```math
\boxed{
C_B^*=2^B r_s-3^k h_s
=\frac{D r_s-3^kS}{2^\ell}.
}
```

Consequently

```math
\boxed{
K_B=A-C_B^*
=\frac{\rho(sa)-D r_s}{2^\ell},
\qquad
\rho(sa)=3^kS+2^\ell A.
}
```

A nonzero legal completion necessarily satisfies

```math
0<C_B^*<A,
\qquad 0<K_B<A.
```

**Proof.** The first factorization is the affine concatenation law applied to
$as$ and $vs$. The suffix-cylinder congruence makes $h_s$ integral, while the
prefix equation $2^B r_s=3^k h_s+C$ gives $C_B^*$. Substitution of the suffix
equation and $D=2^n-3^u$ yields its quotient form. The concatenation law for
$sa$ gives the rotated-numerator form of $K_B$. The strict range is necessary
for a nonzero canonical bridge prefix. $\square$

When CRF-R18 is used with CRF-F8, it inherits CRF-F8's proved scope at the canonical AB
root for a fixed linear cap. A sufficient onset is defined by
$0.211n^{14.3}<2^{\alpha n}$; for $B(n)=\lceil n/4\rceil$, it is $n\ge505$.

### CRF-R19 — Contact-cut first-defect and support reduction

**Status: Proved from CRF-R16 and CRF-R18.** Under CRF-R18, suppose the prefix bridge is
nonzero and let

```math
p=\min\{t<k:L_t>0\}.
```

Then

```math
\boxed{
v_2(K_B)
=v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}\right)
=\left\lfloor\frac{pn}{u}\right\rfloor-1.
}
```

Because $p\mapsto\lfloor pn/u\rfloor$ is strictly increasing on
$1\le p<u$, $v_2(K_B)$ determines at most one possible first phase $p<k$.
Legality additionally requires $a_{p-1}=1$.

Define

```math
\omega_t^{(k)}
=2^{t+\lfloor tz/u\rfloor}3^{k-1-t},
\qquad 0\le t<k.
```

Then

```math
\boxed{
K_B
=\sum_{t<k}\omega_t^{(k)}\left(1-2^{-L_t}\right).
}
```

If $s_{<k}=|\{t<k:L_t>0\}|$, then

```math
\boxed{
K_B>\frac{s_{<k}3^{k-1}}4,
\qquad
s_{<k}<\frac{4K_B}{3^{k-1}}.
}
```

Thus $4K_B/3^{k-1}\le1$ excludes a nonzero bridge; a value at most $2$
forces rank one; and a value at most $3$ forces rank at most two. In the
rank-one case, the valuation-forced phase must satisfy

```math
\boxed{K_B=\frac{\omega_p^{(k)}}2.}
```

**Proof.** CRF-R18 factors the full loss by the odd number $3^{u-k}$, so CRF-R16 gives
the valuation identity. Dividing the rooted-loss expansion by $3^{u-k}$ gives
the local-weight formula. Positivity of $D$ gives

```math
\frac{2^{\lfloor tn/u\rfloor}}{3^t}>\frac12,
```

and every positive bridge coordinate contributes a factor at least $1/2$.
Summing over the support proves the strict bound. Rank one has $L_p=1$ by
first-defect legality, giving the final equality. $\square$

### CRF-R20 — Dual ternary-cylinder address and backward block recurrence

**Status: Proved.** For the mechanical word, put

```math
B_k=\left\lfloor\frac{kn}{u}\right\rfloor,
\qquad
\ell_k=n-B_k,
\qquad
m_k=u-k,
```

and let $s_k$ be the suffix beginning at the $k$-th mechanical one-bit. Define

```math
r_k=r_2(s_k)\in[0,2^{\ell_k}),
\qquad
h_k=T_{s_k}(r_k)
=\frac{3^{m_k}r_k+\rho(s_k)}{2^{\ell_k}}.
```

Then $h_k$ is the least ternary residue dual to $r_k$:

```math
\boxed{
h_k\equiv2^{-\ell_k}\rho(s_k)\pmod{3^{m_k}},
\qquad
0\le h_k<3^{m_k}.
}
```

For $0\le k<u$, set

```math
d_k=B_{k+1}-B_k\in\{1,2\}.
```

There is a unique digit $q_k\in\{0,1,2\}$ such that

```math
\boxed{
r_k
=
\frac{2^{d_k}(r_{k+1}+q_k2^{\ell_{k+1}})-1}{3}.
}
```

The endpoints obey

```math
\boxed{
h_k=h_{k+1}+q_k3^{u-k-1}.
}
```

With $r_u=h_u=0$, iteration gives the base-$3$ address

```math
\boxed{
h_k=\sum_{i=k}^{u-1}q_i3^{u-1-i}.
}
```

**Proof.** The first block of $s_k$ is one odd step followed by $d_k-1$
zero steps. Therefore

```math
y=\frac{3r_k+1}{2^{d_k}}
```

is an integer with suffix itinerary $s_{k+1}$. Reducing $y$ modulo
$2^{\ell_{k+1}}$ gives $r_{k+1}$, while
$0\le y<3\cdot2^{\ell_{k+1}}$ gives a unique quotient
$q_k\in\{0,1,2\}$. This proves the residue recurrence. Applying $s_{k+1}$ to
$y=r_{k+1}+q_k2^{\ell_{k+1}}$ gives the endpoint recurrence. Its iteration
proves the ternary expansion and the bound $h_k<3^{m_k}$. Reducing the defining
formula for $h_k$ modulo $3^{m_k}$ proves the dual congruence. $\square$

### CRF-R21 — Cap validity forces a zero-carry interval

**Status: Proved from CRF-R20.** Define

```math
c_k
=\left\lceil\frac{B_k}{\log_2 3}\right\rceil,
\qquad
t_k=u-c_k.
```

Equivalently, $c_k$ is the least nonnegative integer satisfying
$3^{c_k}\ge2^{B_k}$. If

```math
h_k<2^{B_k},
```

then

```math
\boxed{
q_k=q_{k+1}=\cdots=q_{t_k-1}=0,
\qquad
h_k=h_{t_k},
}
```

where the interval is empty if $t_k\le k$.

**Proof.** For $k\le i<t_k$,

```math
3^{u-1-i}\ge3^{c_k}\ge2^{B_k}.
```

Every digit in CRF-R20 is nonnegative. Hence any $q_i>0$ in this interval would
force $h_k\ge2^{B_k}$. All such digits therefore vanish, and iteration of the
endpoint recurrence gives $h_k=h_{t_k}$. $\square$

### CRF-R22 — Dual singleton and exact cross-radix pinning

**Status: Proved from CRF-R20–CRF-R21 under the stated modulus-domination
hypothesis.** Put

```math
t=t_k,
\qquad
L=t-k,
\qquad
d=B_t-B_k,
```

and let $v_{k,t}$ be the mechanical segment from cut $k$ to cut $t$. If the
CRF-R21 zero-carry interval holds, then

```math
T_{v_{k,t}}(r_k)=r_t
```

and hence

```math
2^d r_t=3^Lr_k+\rho(v_{k,t}),
\qquad
r_t\equiv2^{-d}\rho(v_{k,t})\pmod{3^L}.
```

There is also the exact length identity

```math
\boxed{
\ell_t=n-B_t
=\left\lceil\frac{c_kn}{u}\right\rceil.
}
```

If

```math
3^L>2^{\ell_t},
```

then $0\le r_t<2^{\ell_t}$ turns the ternary congruence into the exact
cross-radix equality

```math
\boxed{
r_t=r_2(s_t)
=\left[2^{-d}\rho(v_{k,t})\right]_{3^L},
}
```

where brackets denote the least nonnegative residue.

**Proof.** Zero carries make each block quotient equal its least binary
residue, so composition from $k$ to $t$ gives the affine segment identity and
its ternary congruence. Since $t=u-c_k$,

```math
B_t
=\left\lfloor n-\frac{c_kn}{u}\right\rfloor
=n-\left\lceil\frac{c_kn}{u}\right\rceil,
```

which proves the length formula. Under modulus domination, the congruence has
at most one representative in $[0,2^{\ell_t})$, proving the equality.
$\square$

The real-valued margin for a cap fraction $\alpha$ is

```math
\alpha
<
\frac{(\log_2 3)^2}
{(\log_2 3)^2+(n/u)\log_2 3+(n/u)^2}.
```

Its right side is greater than $1/4$ throughout the IA AB strip. WU-R5 now
supplies the uniform explicit quarter-cap onset $n=505$.

### CRF-R23 — Direct backward-recurrence precision law

**Status: Proved implementation law for the CRF-R20 recurrence; not an
impossibility theorem for other representations.** Suppose the CRF-R20 backward
recurrence is used modularly to compute $r_t\bmod 3^J$ through
$c=u-t$ remaining odd blocks. Each recurrence step divides its numerator by
$3$, so a residue modulo $3^j$ at the earlier phase requires the input residue
modulo $3^{j+1}$. Consequently the terminal working modulus must be

```math
3^{J+c}.
```

In particular, testing a proposed zero-carry interval from $k$ through $t-1$
of length $L=t-k$ requires $r_t\bmod 3^L$. Direct backward evaluation through
the remaining $c=u-t$ blocks therefore requires working exponent

```math
\boxed{L+c=u-k.}
```

**Proof.** In the CRF-R20 recurrence, exact division by $3$ maps knowledge modulo
$3^{j+1}$ of the numerator to knowledge modulo $3^j$ of the quotient. Iterating
over $c$ backward blocks changes the required exponent from $J$ to $J+c$.
Substitution of $J=L=t-k$ gives $J+c=(t-k)+(u-t)=u-k$. $\square$

Thus a fixed trial depth does not make this direct modular architecture
sublinear in $u$. A compressed first-nonzero-carry evaluator, if available,
must use a different representation or additional family structure.

### CRF-R24 — Mixed-radix cylinder-pair composition

**Status: Proved.** For a binary word $W$, let $R(W)$ be its least parity-
cylinder residue and define $H(W)=T_W(R(W))$. If $n_W=|W|$ and
$u_W=|W|_1$, then

```math
0\le R(W)<2^{n_W},
\qquad
0\le H(W)<3^{u_W},
```

and

```math
2^{n_W}H(W)-3^{u_W}R(W)=\rho(W),
\qquad
H(W)=\left[2^{-n_W}\rho(W)\right]_{3^{u_W}}.
```

For $W=UV$, there is a unique $a\in[0,2^{n_V})$ satisfying

```math
a\equiv
\bigl(R(V)-H(U)\bigr)3^{-u_U}
\pmod{2^{n_V}}.
```

Define

```math
b=\frac{H(U)+3^{u_U}a-R(V)}{2^{n_V}}.
```

Then $0\le b<3^{u_U}$ and the cylinder pair
$\mathcal C(W)=(R(W),H(W))$ obeys

```math
\boxed{R(UV)=R(U)+2^{n_U}a,}
\qquad
\boxed{H(UV)=H(V)+3^{u_V}b.}
```

**Proof.** Every entrance to the cylinder of $U$ has the form
$R(U)+2^{n_U}a$. Its state after $U$ is $H(U)+3^{u_U}a$. The displayed
congruence is precisely the condition that this state enter the cylinder of
$V$, and its unique representative gives the least entrance for $UV$. The
integer quotient $b$ is nonnegative because a nonnegative integer congruent
to $R(V)$ modulo $2^{n_V}$ cannot lie strictly between $0$ and $R(V)$.
The bound follows from $H(U)<3^{u_U}$ and $a<2^{n_V}$. Traversal of $V$
then gives the endpoint identity. $\square$

If $u_U=J$, the leading $J$ ternary digits contributed by $U$ are the digits
of $b$. Thus the corresponding whole carry block vanishes exactly when
$b=0$.

### CRF-R25 — Mixed-radix no-lift factorization

**Status: Proved from CRF-R24.** If

```math
b=0,
\qquad
3^{u_U}>2^{n_V},
```

then

```math
\boxed{a=0,\qquad H(U)=R(V),}
```

and consequently

```math
\boxed{\mathcal C(UV)=\bigl(R(U),H(V)\bigr).}
```

**Proof.** The equation $b=0$ gives
$H(U)+3^{u_U}a=R(V)$. Since
$R(V)<2^{n_V}<3^{u_U}$ and $H(U)\ge0$, any $a\ge1$ is impossible. Hence
$a=0$ and $H(U)=R(V)$. Substitute into CRF-R24. $\square$

Under the CRF-R21–CRF-R22 contact factorization, $U$ is the forced zero-carry segment
and $V$ the terminal suffix. CRF-R25 therefore strengthens the double pin to an
exact entrance–endpoint cylinder match.

### CRF-R26 — Cross-determinant prefix completion

**Status: Proved from CRF-R18–CRF-R19 and CRF-R25 under the stated contact-factorization
hypotheses.** Let a cap-valid mechanical suffix factor as $W=UV$ and satisfy
CRF-R25. Let $P$ be a candidate prefix of length $B$ with $k$ one-bits. Cyclic
closure requires

```math
T_P(H(V))=R(U),
```

so its translation numerator is forced to be

```math
\boxed{
\rho(P)=\Xi(U,V):=2^BR(U)-3^kH(V).
}
```

If $A$ is the mechanical prefix numerator at the same cut, a nonzero legal
AB-floor completion must satisfy

```math
\boxed{0<\Xi(U,V)<A,}
\qquad
\boxed{K_B=A-\Xi(U,V).}
```

All valuation, eligibility, and support conclusions of CRF-R19 therefore apply
to $A-\Xi(U,V)$. In particular, if $p<k$ is the first positive bridge phase,

```math
v_2\!\left(A-\Xi(U,V)\right)
=\left\lfloor\frac{pn}{u}\right\rfloor-1.
```

Because the canonical prefix begins with a one-bit, $\rho(P)$ is odd. Hence

```math
\Xi(U,V)\equiv-H(V)\pmod2
```

forces $H(V)$ to be odd. More generally, mechanical agreement through bit
position $e$ requires $\Xi(U,V)\equiv A\pmod{2^e}$.

**Proof.** Multiply the affine equation for $T_P(H(V))=R(U)$ by $2^B$ to
obtain the formula for $\rho(P)$. The range and residual are exactly CRF-R18's
prefix-completion conditions after CRF-R25 replaces $R(W),H(W)$ by $R(U),H(V)$.
CRF-R19 supplies the valuation and support conclusions. The congruences follow by
reduction modulo $2$ and $2^e$. $\square$

### CRF-R28 — Ordered Christoffel cross-determinant recurrence

**Status: Proved.** For a binary word $W$, put

```math
A_W=3^{u(W)},
\qquad
B_W=2^{n(W)},
\qquad
D_W=B_W-A_W,
```

and define the ordered fixed-point cross determinant

```math
\boxed{
\Omega(U,V)=D_V\rho_U-D_U\rho_V.
}
```

When $D_UD_V\ne0$,

```math
\Omega(U,V)
=D_UD_V
\left(
\frac{\rho_U}{D_U}-\frac{\rho_V}{D_V}
\right).
```

Using $\rho_{UV}=A_V\rho_U+B_U\rho_V$, the exact ordered concatenation laws
are

```math
\boxed{\Omega(UV,V)=A_V\Omega(U,V),}
\qquad
\boxed{\Omega(U,UV)=B_U\Omega(U,V).}
```

The corresponding reversed comparisons are

```math
\boxed{\Omega(VU,U)=-A_U\Omega(U,V),}
\qquad
\boxed{\Omega(UV,U)=-B_U\Omega(U,V).}
```

Consequently, if an ordered neighboring Christoffel pair starts with
$\Omega=\pm1$ and evolves by the two ordered Stern–Brocot moves

```math
(U,V)\longmapsto(UV,V),
\qquad
(U,V)\longmapsto(U,UV),
```

then

```math
\boxed{\Omega(U,V)=\pm2^\alpha3^\beta.}
```

The compact exponent state obeys

```math
(\alpha,\beta)\longmapsto(\alpha,\beta+u_V)
```

under the first move and

```math
(\alpha,\beta)\longmapsto(\alpha+n_U,\beta)
```

under the second.

**Proof.** Substitute the concatenation formula for $\rho_{UV}$ and
$D_{UV}=B_UB_V-A_UA_V$ into each cross determinant and collect terms. The
first ordered move multiplies $\Omega$ by $A_V=3^{u_V}$; the second multiplies
it by $B_U=2^{n_U}$. Induction from the neighboring base pair gives the signed
monomial and exponent recurrences. $\square$

### CRF-R29 — Favorable-node no-lift exclusion

**Status: Proved conditional exclusion from CRF-R25 and CRF-R28, with the terminal
child discharged by the imported mechanical-cycle exclusions.** Suppose an
CRF-R25 contact factorization $W=UV$ has $b=0$ and define

```math
N=H(U)=R(V),
\qquad
s=R(U)-N,
\qquad
t=N-H(V).
```

Then

```math
\boxed{
\Omega(U,V)=D_UB_Vt-D_VA_Us.
}
```

If, in addition,

```math
A_U>B_V,
\qquad
u_U>u_V,
\qquad
v_3\!\left(\Omega(U,V)\right)\ge u_U,
```

then $t=0$, so

```math
\boxed{R(V)=H(V).}
```

Thus $V$ itself has an integer fixed point. For a nonempty Christoffel child,
this cannot supply a positive nontrivial least-period cycle: $D_V<0$ has the
wrong fixed-point sign; a primitive mechanical child with $D_V>0$ is excluded
by the imported Knight theorem; and a proper power is excluded by
least-period primitivity. Hence a hypothetical positive nontrivial
least-period cycle in this contact setting cannot have $b=0$ at such a
favorable node.

**Proof.** The affine identities for $U$ and $V$ give

```math
\rho_U=D_UN-A_Us,
\qquad
\rho_V=D_VN-B_Vt,
```

which yield the cross equation. Reducing it modulo $A_U=3^{u_U}$ gives

```math
\Omega(U,V)\equiv D_UB_Vt\pmod{3^{u_U}}.
```

Both $D_U$ and $B_V$ are units modulo $3^{u_U}$, so the valuation hypothesis
forces $3^{u_U}\mid t$. Meanwhile

```math
|t|=|R(V)-H(V)|
<\max(2^{n_V},3^{u_V})
<3^{u_U},
```

using $A_U>B_V$ and $u_U>u_V$. Therefore $t=0$. The remaining exclusions are
the stated imported results. $\square$

### CRF-R30 — Standard-pair favorable-node incompatibility

**Status: Proved from the CRF-R28 ordered grammar.** In the ordered standard-pair
trace based at the parity blocks $(1,10)$, write

```math
\Omega(U_{\mathrm L},U_{\mathrm R})
=2^\alpha3^\beta.
```

At every grammar node,

```math
\boxed{
\alpha=n(U_{\mathrm R})-1,
\qquad
\beta=u(U_{\mathrm L})-1.
}
```

Consequently neither orientation of the neighboring pair can satisfy both

```math
u_U>u_V
\qquad\text{and}\qquad
v_3(\Omega(U,V))\ge u_U.
```

Thus the CRF-R29 $3$-favorable criterion has no coverage on the ordered
neighboring standard-pair grammar itself.

**Proof.** At the base pair,
$\alpha=1=n(10)-1$ and $\beta=0=u(1)-1$. A right update appends
$U_{\mathrm L}$ to $U_{\mathrm R}$ and adds $n(U_{\mathrm L})$ to $\alpha$,
preserving the first identity while changing neither $U_{\mathrm L}$ nor
$\beta$. A left update replaces
$U_{\mathrm L}$ by $U_{\mathrm L}U_{\mathrm R}$ and adds
$u(U_{\mathrm R})$ to $\beta$, preserving the second identity while changing
neither $U_{\mathrm R}$ nor $\alpha$. If the CRF-R29 orientation takes
$U=U_{\mathrm L}$, then $\beta=u_U-1<u_U$. If it takes
$U=U_{\mathrm R}$ and $\beta\ge u_U$, then
$u(U_{\mathrm L})-1\ge u(U_{\mathrm R})$, so $u_U<u_V$. $\square$

This incompatibility is specific to the neighboring standard-pair trace and
the CRF-R29 threshold. It does not exclude a different intercept-aware factor
grammar or a different structured obstruction.

### CRF-R31 — One-ternary-digit residual confinement

**Status: Proved from CRF-R25, CRF-R29's cross equation, and CRF-R30.** Consider the
ordered standard-pair orientation

```math
U=U_{\mathrm L},
\qquad
V=U_{\mathrm R},
```

and suppose the CRF-R25 no-lift and size hypotheses hold:

```math
b=0,
\qquad
3^{u_U}>2^{n_V},
\qquad
u_U>u_V.
```

Put $t=R(V)-H(V)$. Then

```math
\boxed{
t=c(U,V)3^{u_U-1},
\qquad
c(U,V)\in\{-2,-1,1,2\}.
}
```

The coefficient is determined modulo $3$ by

```math
\boxed{
c(U,V)\equiv2^{-n_U-1}\pmod3.
}
```

Equivalently,

```math
c(U,V)\in
\begin{cases}
\{1,-2\}, & n_U\text{ odd},\\
\{2,-1\}, & n_U\text{ even}.
\end{cases}
```

**Proof.** CRF-R30 gives
$\Omega(U,V)=2^{n_V-1}3^{u_U-1}$. The CRF-R29 cross equation reduced modulo
$3^{u_U}$ is

```math
D_UB_Vt\equiv\Omega(U,V)\pmod{3^{u_U}}.
```

Since $D_UB_V$ is a ternary unit, this congruence gives
$v_3(t)=u_U-1$. The size hypotheses give

```math
|t|<\max(2^{n_V},3^{u_V})<3^{u_U},
```

so $t=c3^{u_U-1}$ with $0<|c|<3$. Dividing the congruence by
$3^{u_U-1}$ and using
$D_U\equiv2^{n_U}\pmod3$ and $B_V=2^{n_V}$ yields

```math
c\equiv
2^{n_V-1-n_U-n_V}
=2^{-n_U-1}pmod3.
```

The parity cases follow. $\square$

CRF-R31 confines the boundary mismatch to two signed possibilities but does not
determine its sign. No cycle exclusion follows from this result alone.

### CRF-R32 — Cycle-facing weighted-support budget

**Status: Proved from CRF-R3 and CRF-R14–CRF-R15, conditional on the imported Barina
verification used by CRF-R15.** Put

```math
X=2^{71},
\qquad
\beta_{\mathrm{basin}}=1-\frac{X}{m_A}.
```

For a hypothetical least-period nontrivial positive integer cycle,
$m_A\ge X$ and its canonical bridge satisfies

```math
\boxed{
\sum_{t:L_t>0}\omega_t
\le 2M_{u,z}\beta_{\mathrm{basin}}.
}
```

Consequently, with $s(L)=|\{t:L_t>0\}|$,

```math
\boxed{
s(L)<4S_u(\Lambda_{n,u})\beta_{\mathrm{basin}}.
}
```

In particular,

```math
4S_u(\Lambda_{n,u})\beta_{\mathrm{basin}}\le r+1
\quad\Longrightarrow\quad
s(L)\le r.
```

Thus thresholds $1$, $2$, and $3$ respectively force rank zero, rank at most
one, and rank at most two. Rank zero is excluded for a nontrivial cycle by CRF-F7;
the latter two cases are exhausted by the corresponding CRF-R11 formulas.

**Proof.** CRF-R15 and nonnegativity of $\Delta_{\mathrm{rot}}$ give

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}
\le D(m_A-X)
=M_{u,z}\beta_{\mathrm{basin}}.
```

CRF-R3 gives
$\Delta_{\mathrm{AB}}^{\mathrm{root}}\ge
\frac12\sum_{L_t>0}\omega_t$, proving the weighted bound. Since
$\omega_t>3^{u-1}/2$ and CRF-R10 gives
$M_{u,z}\le3^{u-1}S_u(\Lambda_{n,u})$, the weighted bound implies
$s(L)<4S_u(\Lambda_{n,u})\beta_{\mathrm{basin}}$. The integer-rank
consequences follow from strictness. $\square$

The weighted inequality is the primary statement. For any specified legal
support family, comparison of its minimum exact total weight with
$2M_{u,z}\beta_{\mathrm{basin}}$ can improve the cardinality corollary.

### CRF-R33 — Standard-pair residual divisibility

**Status: Proved from CRF-R29–CRF-R31.** Under the hypotheses and standard orientation
of CRF-R31, put

```math
s=R(U)-H(U),
\qquad
t=R(V)-H(V)=c(U,V)3^{u_U-1}.
```

Then

```math
\boxed{
3D_Vs
=2^{n_V-1}\bigl(2c(U,V)D_U-1\bigr),
}
```

and hence

```math
\boxed{D_V\mid 2c(U,V)D_U-1.}
```

If $D_V<0$, then $R(V)-H(V)<0$. Therefore CRF-R31's two-element signed class
collapses to

```math
c(U,V)=
\begin{cases}
-2,&n_U\text{ odd},\\
-1,&n_U\text{ even}.
\end{cases}
```

**Proof.** Substitute CRF-R31's expression for $t$ and CRF-R30's expression
$\Omega(U,V)=2^{n_V-1}3^{u_U-1}$ into CRF-R29's cross equation, then divide by
$3^{u_U-1}$. Since $D_V$ is coprime to $6$, the displayed divisibility
follows. Finally,

```math
H(V)-R(V)=\frac{\rho_V-D_VR(V)}{2^{n_V}}>0
```

when $D_V<0$, which fixes the negative member of CRF-R31's parity class.
$\square$

CRF-R33 is an exact residual filter. It does not assert that its divisibility is
impossible along the standard-pair grammar.

### CRF-R34 — Exact complete cyclic response of a legal singleton

**Status: Proved.** Let

```math
a_j
=left\lfloor\frac{(j+1)z}{u}\right\rfloor
-\left\lfloor\frac{jz}{u}\right\rfloor
```

be the lower-mechanical gap word in its trough orientation, so
$A_i=F_i(a)$ and $A_0=M_{u,z}$. Fix a legal singleton phase
$1\le p<u$ with $a_{p-1}=1$, and put

```math
\boldsymbol\gamma=a-e_{p-1}+e_p,
\qquad
G_i=F_i(\boldsymbol\gamma),
\qquad
r_i=(p-i)\bmod u.
```

For $i\ne p$, define the transported singleton amplitude

```math
E_i^{(p)}
=2^{r_i+P_i^a(r_i)-1}3^{u-1-r_i}.
```

Then the full cyclic profile is

```math
\boxed{G_i=A_i-E_i^{(p)}\qquad(i\ne p),}
```

while at the seam

```math
\boxed{G_p=2A_p-3^{u-1}>A_p.}
```

In particular, the seam cannot minimize the singleton profile. At the
mechanical trough,

```math
E_0^{(p)}
=\frac{\omega_p}{2},
\qquad
G_0=M_{u,z}-\frac{\omega_p}{2}.
```

Put

```math
h_i=A_i-M_{u,z},
\qquad
C_i^{(p)}=E_i^{(p)}-h_i
\quad(i\ne p).
```

The exact total and root-competition losses are therefore

```math
\boxed{
M_{u,z}-\rho_{\min}([a-e_{p-1}+e_p])
=\max_{i\ne p}C_i^{(p)},
}
```

```math
\boxed{
\Delta_{\mathrm{rot}}(e_p)
=\max_{i\ne p}C_i^{(p)}-\frac{\omega_p}{2}.
}
```

For cyclic indices $i\notin\{p-1,p\}$, the amplitude and contrast propagate
by

```math
\boxed{
2^{a_i+1}E_{i+1}^{(p)}=3E_i^{(p)},
}
```

```math
\boxed{
2^{a_i+1}C_{i+1}^{(p)}
=3C_i^{(p)}+(2^{a_i+1}-3)M_{u,z}-D.
}
```

Equivalently, away from the two source boundaries,

```math
C_{i+1}^{(p)}
=
\begin{cases}
(3C_i^{(p)}-M_{u,z}-D)/2,&a_i=0,\\
(3C_i^{(p)}+M_{u,z}-D)/4,&a_i=1.
\end{cases}
```

**Proof.** For $i\ne p$, the cyclic prefix from root $i$ encounters the
$-e_{p-1}$ boundary exactly $r_i$ gaps later and the compensating $+e_p$
boundary one gap after that. Hence

```math
P_i^{\boldsymbol\gamma}(t)-P_i^a(t)
=
\begin{cases}
-1,&t=r_i,\\
0,&t\ne r_i.
\end{cases}
```

Exactly one term in the gap-prefix formula is halved, proving
$G_i=A_i-E_i^{(p)}$. At $i=p$, every noninitial prefix contains $+e_p$ but
not the terminal $-e_{p-1}$, so every noninitial term doubles. This gives
$G_p=2A_p-3^{u-1}$; it exceeds $A_p$ because $A_p>3^{u-1}$.

At root zero, $r_0=p$ and
$P_0^a(p)=\lfloor pz/u\rfloor$, so
$E_0^{(p)}=\omega_p/2$. Since $G_0<M_{u,z}$ while
$G_p>A_p\ge M_{u,z}$, the seam is not a minimizer. Thus

```math
\rho_{\min}([a-e_{p-1}+e_p])
=\min_{i\ne p}(A_i-E_i^{(p)})
=M_{u,z}-\max_{i\ne p}(E_i^{(p)}-h_i),
```

which proves the two loss identities.

Finally, if $i\notin\{p-1,p\}$, the mechanical and singleton profiles use
the same local gap $a_i=\gamma_i$. Subtracting their adjacent-root recurrences
gives the amplitude transport. Subtracting the centered mechanical recurrence

```math
2^{a_i+1}h_{i+1}
=3h_i+(3-2^{a_i+1})M_{u,z}+D
```

from it gives the contrast recurrence and its two displayed branches.
$\square$

CRF-R34 reduces the singleton Green problem to classifying the maximizing phases
of $C_i^{(p)}$. It does not assert a clearance sign, equality classification,
or integer-cycle exclusion.

### CRF-R35 — Exact bridge gauge and Green superposition

**Status: Proved.** Let $L=(L_0,\ldots,L_u)$ be any legal canonical bridge,
with $L_u=L_0=0$, and let

```math
\gamma_i=a_i+L_i-L_{i+1}.
```

Write

```math
\alpha_i=\frac{A_i}{D},
\qquad
x_i(L)=\frac{F_i(\boldsymbol\gamma)}D,
\qquad
y_i=2^{-L_i}x_i(L),
\qquad
Z_i=\alpha_i-y_i.
```

Then the diagonal gauge removes the bridge from the recurrence coefficients:

```math
\boxed{
2^{a_i+1}y_{i+1}=3y_i+2^{-L_i}.
}
```

Consequently, the response satisfies the fixed mechanical Green equation

```math
\boxed{
2^{a_i+1}Z_{i+1}=3Z_i+(1-2^{-L_i}).
}
```

Define the cyclic mechanical operator

```math
(\mathcal G_aY)_i=2^{a_i+1}Y_{i+1}-3Y_i.
```

Its monodromy is $3^u/2^n<1$, so it has a unique positive inverse. Since

```math
1-2^{-L_i}=\sum_{h=1}^{L_i}2^{-h},
```

the response has the exact level-set decomposition

```math
\boxed{
Z
=\sum_{h\ge1}2^{-h}
\mathcal G_a^{-1}\mathbf1_{\{L\ge h\}}.
}
```

Each level set is a disjoint union of the laminar bridge intervals. Thus
interval Green responses superpose exactly; there is no algebraic interaction
term. The remaining nonlinearities are the inverse gauge

```math
x_i(L)=2^{L_i}(\alpha_i-Z_i),
```

the cyclic minimum, and the arithmetic admissibility constraints.

**Proof.** Substitute $\gamma_i=a_i+L_i-L_{i+1}$ and
$x_i=2^{L_i}y_i$ into

```math
2^{\gamma_i+1}x_{i+1}=3x_i+1
```

and divide by $2^{L_i}$. Subtract the resulting recurrence from
$2^{a_i+1}\alpha_{i+1}=3\alpha_i+1$ to obtain the Green equation. The product
of its homogeneous one-step multipliers is $3^u/2^n<1$, which gives a unique
cyclic solution and positivity for nonnegative forcing. The level-set formula
then follows from the finite geometric decomposition of $1-2^{-L_i}$ and
linearity. $\square$

### CRF-R36 — Green-column partition and singleton relative-floor bounds

**Status: Proved from CRF-R35.** For every phase $p$, let $Z^{(p)}$ be the formal
half-strength point-source column

```math
Z^{(p)}=\frac12\mathcal G_a^{-1}e_p.
```

The phase need not define a legal bridge for this algebraic partition. Then

```math
\boxed{
\alpha_i=2\sum_{p=0}^{u-1}Z_i^{(p)}.
}
```

Hence

```math
\pi_i(p)=\frac{2Z_i^{(p)}}{\alpha_i}
```

is a strictly positive probability distribution on source phases. If
$L=e_p$ is legal, then

```math
\frac{x_i(e_p)}{\alpha_i}
=1-\frac{\pi_i(p)}2
\quad(i\ne p),
```

while

```math
\frac{x_p(e_p)}{\alpha_p}=2-\pi_p(p)>1.
```

In particular,

```math
\boxed{
m(e_p)>\frac{m_A}{2}.
}
```

There is also a row-uniform balanced-weight sharpening. Put

```math
\Lambda_{n,u}=\frac{2^n}{3^u},
\qquad
S_u(\Lambda)=\sum_{t=0}^{u-1}\Lambda^{t/u}.
```

Then

```math
\boxed{
\pi_i(p)<\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})},
}
```

and every legal singleton satisfies

```math
\boxed{
m(e_p)
>m_A\left(1-\frac{2\Lambda_{n,u}}{S_u(\Lambda_{n,u})}\right).
}
```

Since the canonical root has $x_0(e_p)<m_A$, this gives

```math
0<\frac{m_A-m(e_p)}{m_A}
<\frac{2\Lambda_{n,u}}{S_u(\Lambda_{n,u})}.
```

Along a near-critical family with $u\to\infty$ and
$\Lambda_{n,u}\to1^+$, the relative singleton floor loss is therefore
$O(1/u)$.

**Proof.** The mechanical forcing is
$\mathbf1=\sum_pe_p$. Apply $\mathcal G_a^{-1}$ and compare with
$\mathcal G_a\alpha=\mathbf1$ to obtain the partition. Positivity of the
inverse makes every column positive, so $0<\pi_i(p)<1$ when $u>1$. CRF-R35's
inverse gauge gives the two normalized singleton formulas and hence the
half-floor bound.

For the sharpening, let

```math
w_{i,t}=2^{t+P_i^a(t)}3^{u-1-t}.
```

Under $t=(p-i)\bmod u$, direct Green transport gives

```math
\pi_i(p)=\frac{w_{i,t}}{A_i}.
```

Every rotation of a mechanical word is balanced, so

```math
-1<P_i^a(t)-\frac{tz}{u}<1.
```

Therefore

```math
\frac12\,3^{u-1}\Lambda_{n,u}^{t/u}
<w_{i,t}
<2\,3^{u-1}\Lambda_{n,u}^{t/u}.
```

Summing the lower bound in the denominator and using
$\Lambda^{t/u}<\Lambda$ in the numerator proves the bound on $\pi_i(p)$.
The floor and relative-loss statements follow from the normalized singleton
formulas and $\alpha_i\ge m_A$. Finally,
$S_u(\Lambda_{n,u})\sim u$ along the stated near-critical family. $\square$

CRF-R36 proves that the exact singleton Green response cannot force entry into a
fixed finite basin along any family with $m_A\to\infty$. It does not exclude
singleton cycles and does not rule out every possible Archimedean structural
argument. Within the present two-front program, it makes arithmetic
nonattainment or a cylinder incompatibility an essential part of closure.

### CRF-R37 — Knight one-defect reverse-root residual

**Status: Proved from Knight's exact high-cycle cancellation and CRF-R34.** Assume
$0<z\le u$ and $\gcd(n,u)=1$. Let $h$ be the upper-Christoffel high-cycle parity word, rooted
with one-positions

```math
d_t=\left\lfloor\frac{tn}{u}\right\rfloor,
\qquad 0\le t<u,
```

and put $D=2^n-3^u>0$. Knight's reverse-root rotation is

```math
q\equiv u^{-1}\pmod n,
\qquad 1\le q<n,
```

so $h^{(q)}=h^R$. For a legal singleton phase $p$, write

```math
\operatorname{pos}(p)=\left\lfloor\frac{pn}{u}\right\rfloor
```

for its mechanical one-position, and let $s_p$ be the parity word obtained by
the adjacent interchange at positions
$\operatorname{pos}(p)-1,\operatorname{pos}(p)$:

```math
01\longmapsto10.
```

At the displayed root, define

```math
E_0
=2^{\operatorname{pos}(p)-1}3^{u-1-p}
=\frac{\omega_p}{2}.
```

At the reverse-aligned root put

```math
j_p=(\operatorname{pos}(p)-q)\bmod n,
\qquad
r_p=\sum_{t=0}^{j_p-1}h_t^{(q)},
```

and define

```math
E_q=2^{j_p-1}3^{u-1-r_p}.
```

Then $j_p>0$ and the exact one-defect Knight combination is

```math
\boxed{
3\rho(s_p)-\rho(s_p^{(q)})+D
=2^{n-1}-3E_0+E_q.
}
```

Consequently, integer admissibility of the singleton implies the sparse
necessary congruence

```math
\boxed{
D\mid 2^{n-1}-3E_0+E_q.
}
```

**Proof.** Knight proves the exact identity

```math
3\rho(h)-\rho(h^R)+D=2^{n-1}
```

from the Christoffel factorization $h=1c0$, $h^R=0c1$. Moving the $p$th one
from position $\operatorname{pos}(p)$ to $\operatorname{pos}(p)-1$ changes
its numerator term by

```math
\rho(s_p)-\rho(h)=-E_0.
```

After rotating both words by $q$, the moved one lies at position $j_p$. It
cannot lie at position zero: $h^{(q)}=h^R$ begins with zero, whereas every
$\operatorname{pos}(p)$ is a one-position. Its rank among the rotated
one-positions is $r_p$, so

```math
\rho(s_p^{(q)})-\rho(h^R)=-E_q.
```

Substitution into Knight's identity proves the displayed equality. If $s_p$
is integer admissible, $D$ divides the numerator at every rotation, including
roots zero and $q$, and therefore divides the right-hand residual. $\square$

CRF-R37 is the exact perturbative extension of Knight's proof to a singleton. It
is not a positive-margin estimate and does not itself exclude the singleton.
It converts Knight's pure power-of-two contradiction into a three-monomial
modular obstruction.

### CRF-R38 — One-variable Knight polynomial and reversal discrepancy

**Status: Proved from CRF-R37.** Retain CRF-R37's coprime-row hypotheses and choose the
unique integers $q,k$ with

```math
1\le q<n,
\qquad
qu-kn=1.
```

Since $D$ is coprime to $6$, define the unit

```math
\gamma=2^q3^{-k}\pmod D.
```

Then

```math
\boxed{
\gamma^u\equiv2,
\qquad
\gamma^n\equiv3
\pmod D.
}
```

Consequently every $2$-$3$ monomial has the one-dimensional representation

```math
\boxed{
2^a3^b\equiv\gamma^{ua+nb}\pmod D.
}
```

For a legal singleton phase $p$, put

```math
\delta
=np-u\left\lfloor\frac{np}{u}\right\rfloor
=pz\bmod u.
```

At Knight's reverse-aligned root, CRF-R37's corresponding discrepancy is exactly

```math
\boxed{
\delta_q=\delta+1-n.
}
```

Moreover, singleton legality is equivalent to

```math
1\le\delta<z.
```

As $p$ ranges over the legal singleton phases, $\delta$ ranges bijectively over
$\{1,\ldots,z-1\}$. CRF-R37's necessary congruence therefore collapses to

```math
\boxed{
\gamma^{\delta+1}-\gamma+1\equiv0\pmod D,
\qquad
1\le\delta<z.
}
```

In particular, every admissible singleton must satisfy

```math
\boxed{
\gcd(D,\gamma^\delta-1)=1.
}
```

Equivalently, for every prime divisor $r$ of $D$,

```math
\operatorname{ord}_r(\gamma)\nmid\delta.
```

**Proof.** From $qu-kn=1$ and $2^n\equiv3^u\pmod D$,

```math
\gamma^u
=2^{qu}3^{-ku}
\equiv2,
\qquad
\gamma^n
=2^{qn}3^{-kn}
\equiv3^{qu-kn}=3.
```

The monomial representation follows immediately.

At the displayed root the adjacent-swap monomial has binary length
$\operatorname{pos}(p)$ and odd rank $p$, so its determinant discrepancy is
$np-u\operatorname{pos}(p)=\delta$. Write $qu=1+kn$. The number of high-word
ones strictly before the zero-position $q$ is $k+1$. If
$\operatorname{pos}(p)>q$, the
reverse-aligned length and rank are

```math
j_p=\operatorname{pos}(p)-q,
\qquad
r_p=p-k-1;
```

if $\operatorname{pos}(p)<q$, they are

```math
j_p=\operatorname{pos}(p)-q+n,
\qquad
r_p=p+u-k-1.
```

The equality $\operatorname{pos}(p)=q$ is impossible because
$\operatorname{pos}(p)$ is a one-position while $h^{(q)}=h^R$ begins at the
zero-position $q$. Both cases give

```math
nr_p-uj_p=\delta+1-n.
```

For a local swap monomial $E=2^{\ell-1}3^{u-1-r}$ with discrepancy
$\eta=nr-u\ell$, its one-dimensional exponent is

```math
u(\ell-1)+n(u-1-r)=u(n-1)-n-\eta.
```

Apply this to $E_0,E_q$ in CRF-R37, divide by the unit corresponding to $E_q$,
and substitute $\delta_q=\delta+1-n$. The normalized residual is

```math
1+\gamma^{\delta+1}-\gamma.
```

Finally, $a_{p-1}=1$ exactly when adding $z$ to the preceding mechanical
remainder crosses $u$; the post-crossing remainder is then
$\delta=pz\bmod u<z$. Coprimality makes $p\mapsto pz\bmod u$ a permutation of
the nonzero residues, proving the legal-phase bijection. If a prime
$r\mid D$ also divided $\gamma^\delta-1$, the normalized polynomial would be
$1\pmod r$, a contradiction. $\square$

CRF-R38 removes the reverse phase and both monomial exponent pairs from the
coprime Knight obstruction. The open coprime singleton problem is now whether
the canonical unit $\gamma$ can satisfy the displayed polynomial for any
$1\le\delta<z$. This remains a compressed consequence of the complete
one-root divisibility criterion, not an independent lattice obstruction.

### CRF-R39 — Short-side Knight polynomial and opposite-edge filter

**Status: Proved from CRF-R38.** Put

```math
m=z-\delta,
\qquad
1\le m<z.
```

CRF-R38's necessary polynomial is equivalent, using
$\gamma^z\equiv3/2\pmod D$, to

```math
\boxed{
2\gamma^m-2\gamma^{m-1}-3\equiv0\pmod D.
}
```

Thus every legal coprime singleton has a necessary polynomial of degree at
most

```math
\min(\delta+1,z-\delta)
\le\left\lceil\frac z2\right\rceil.
```

At the opposite edge $\delta=z-1$, one has $m=1$ and hence

```math
\gamma\equiv\frac52\pmod D.
```

Consequently,

```math
\boxed{
\operatorname{rad}(D)
\mid
\gcd\left(5^u-2^{u+1},\,5^n-3\cdot2^n\right).
}
```

**Proof.** Multiply
$\gamma^{\delta+1}-\gamma+1\equiv0$ by $\gamma^{m-1}$ and use
$m+\delta=z$:

```math
\gamma^z-\gamma^m+\gamma^{m-1}\equiv0.
```

Since $\gamma^z=\gamma^{n-u}\equiv3/2$, the complementary polynomial follows.
Choosing the smaller of its degree $m$ and CRF-R38's degree $\delta+1$ gives the
degree bound. When $m=1$, $2\gamma-5\equiv0$. For every prime $r\mid D$,
raising $\gamma=5/2$ to powers $u$ and $n$ and using
$\gamma^u=2$, $\gamma^n=3$ gives

```math
5^u\equiv2^{u+1},
\qquad
5^n\equiv3\cdot2^n
\pmod r.
```

Taking all prime divisors of $D$ proves the radical divisibility. $\square$

CRF-R39 pairs the legal remainders by distance from the two boundaries. Its
opposite-edge statement is an exact filter, not yet an exclusion.

### CRF-R40 — Complete exclusion of the coprime $\delta=1$ singleton family

**Status: Proved from CRF-R38.** No integer-admissible legal singleton exists in a
coprime positive-denominator row with

```math
\delta=pz\bmod u=1.
```

Equivalently, the unique legal singleton phase corresponding under CRF-R38 to the
first post-crossing mechanical remainder is excluded for every such row.

**Proof.** Suppose an admissible singleton had $\delta=1$. CRF-R38 gives

```math
\gamma^2-\gamma+1\equiv0\pmod D.
```

For every prime $r\mid D$, this implies $\gamma^3\equiv-1$ and
$\gamma^6\equiv1\pmod r$. Since $\gamma^u=2$ and $\gamma^n=3$ modulo $r$,

```math
2^6\equiv1,
\qquad
3^6\equiv1
\pmod r.
```

Therefore

```math
r\mid\gcd(2^6-1,3^6-1)
=\gcd(63,728)=7.
```

Every prime divisor of $D$ is consequently $7$. Here $D>1$: the existence of
a legal singleton gives $u\ge2$ and $z\ge2$, hence $n\ge4$, and
$D=2^n-3^u$ is $7$ or $5$ modulo $8$ according as $u$ is even or odd. Thus

```math
D=7^a
\qquad(a\ge1).
```

Reducing $2^n-3^u=7^a$ modulo $3$ gives $2^n\equiv1\pmod3$, so $n$ is even.

On the other hand, the roots of $X^2-X+1$ modulo $7$ are $3$ and $5$. If
$\gamma\equiv3\pmod7$, then $\gamma^u=2$ and $\gamma^n=3$ force

```math
u\equiv2\pmod6,
\qquad
n\equiv1\pmod6.
```

If $\gamma\equiv5\pmod7$, they force

```math
u\equiv4\pmod6,
\qquad
n\equiv5\pmod6.
```

Both cases make $n$ odd, contradicting the preceding parity conclusion.
$\square$

CRF-R40 is the first complete coprime singleton remainder family excluded by the
new Knight-polynomial mechanism. It is a genuine one-defect extension of
Knight's reversal arithmetic and is distinct from CRF-R17's earlier universal
$p=1$ exclusion. It covers only coprime singleton rows with $\delta=1$; it
does not exclude the other $z-2$ legal remainder families or noncoprime
singleton rows.

### CRF-R41 — Exact fixed-boundary-distance resultant divisibility

**Status: Proved from CRF-R38–CRF-R39.** Let a legal singleton be integer-admissible in
a coprime positive-denominator row, and put

```math
m=z-\delta,
\qquad
P_m(X)=2X^m-2X^{m-1}-3.
```

Define the integer resultants

```math
U_m(u)
=
\operatorname{Res}_X(P_m(X),X^u-2),
```

and

```math
V_m(z)
=
\operatorname{Res}_X(P_m(X),2X^z-3).
```

Then

```math
\boxed{
D\mid U_m(u),
\qquad
D\mid V_m(z),
\qquad
D\mid\gcd(U_m(u),V_m(z)).
}
```

At the opposite edge $m=1$, this specializes to the stronger exact filter

```math
\boxed{
D
\mid
\gcd\!\left(5^u-2^{u+1},\,5^n-3\cdot2^n\right).
}
```

**Proof.** CRF-R39 gives $P_m(\gamma)=0$ modulo $D$. The canonical unit also
satisfies

```math
\gamma^u=2,
\qquad
2\gamma^z=3
\pmod D.
```

For integral polynomials $f,\boldsymbol\gamma$, the resultant has an integral Bézout identity
$\operatorname{Res}(f,g)=A(X)f(X)+B(X)g(X)$. Apply this first to
$(P_m,X^u-2)$ and then to $(P_m,2X^z-3)$, evaluate at $X=\gamma$ in
$\mathbb Z/D\mathbb Z$, and obtain both divisibilities.

If $m=1$, then $P_1(\gamma)=2\gamma-5=0$. Since $D$ is odd,
$\gamma=5/2$ modulo $D$. Raising to $u$ and using $\gamma^u=2$ gives

```math
5^u\equiv2^{u+1}\pmod D.
```

Also $\gamma^n=3$, so

```math
5^n\equiv3\cdot2^n\pmod D.
```

Thus $D$ divides both displayed residuals and their gcd. $\square$

CRF-R41 is an exact necessary condition, not by itself an exclusion. CRF-R43 below
supersedes the proposed recurrence-gcd route for asymptotic singleton closure.

### CRF-R42 — Exact exclusion of every noncoprime singleton row

**Status: Proved.** Let $d=\gcd(n,u)=\gcd(u,z)>1$ and write

```math
(n,u,z)=d(n_0,u_0,z_0),\qquad
A=2^{n_0},\qquad B=3^{u_0}.
```

Then

```math
D=(A-B)S_d,\qquad
S_d=\sum_{j=0}^{d-1}A^jB^{d-1-j},
```

and the mechanical numerator factors as

```math
M_{u,z}=S_dM_{u_0,z_0}.
```

Every legal singleton has

```math
F(e_p)=M_{u,z}-\frac{\omega_p}{2}.
```

If $D\mid F(e_p)$, then $S_d\mid\omega_p/2$. But

```math
S_d\equiv1\pmod2,\qquad
S_d\equiv A^{d-1}\not\equiv0\pmod3,
```

so $\gcd(S_d,6)=1$, whereas $\omega_p/2$ is a positive $2$-$3$ monomial.
Since $S_d>1$, this is impossible. Hence

```math
\boxed{
\gcd(n,u)>1
\Longrightarrow
D\nmid F(e_p)
\text{ for every legal singleton }e_p.
}
```

*By the geometric-cofactor factorization and the $2$-$3$-smoothness of
$\omega_p/2$.*

**Derivation of the factorization.** Put $t=ju_0+s$, $0\le s<u_0$.
Then

```math
\left\lfloor\frac{tz}{u}\right\rfloor
=jz_0+\left\lfloor\frac{sz_0}{u_0}\right\rfloor,
```

and therefore

```math
\omega_{ju_0+s}^{(u,z)}
=A^jB^{d-1-j}\omega_s^{(u_0,z_0)}.
```

Summing first over $j$ and then over $s$ gives the displayed identity.
$\square$

### CRF-R43 — Dual resultant divisibility and uniform size bounds

**Status: Proved for coprime positive-denominator AB rows.** Define

```math
f_\delta(X)=X^{\delta+1}-X+1,
\qquad
R_\delta(u)=\operatorname{Res}_X(f_\delta(X),X^u-2),
```

and retain $P_m,V_m$ from CRF-R41 with $m=z-\delta$. Every
integer-admissible legal singleton satisfies

```math
\boxed{D\mid R_\delta(u),\qquad D\mid V_m(z).}
```

Both resultants are nonzero: $X^u-2$ is Eisenstein at $2$ and has degree
$u>\delta+1$, while $2X^z-3$ is Eisenstein at $3$ and has degree $z>m$.

Let $\mathcal M$ denote Mahler measure. Landau's bound gives

```math
\mathcal M(f_\delta)\le\sqrt3,
\qquad
\mathcal M(P_m)\le\sqrt{17}\quad(m\ge2).
```

Consequently,

```math
0<|R_\delta(u)|
\le3^{\delta+1+u/2},
```

and

```math
0<|V_m(z)|
\le5^m17^{z/2}\quad(m\ge2).
```

For the second bound, if $\beta_1,\ldots,\beta_m$ are the roots of $P_m$,
then

```math
V_m(z)=2^z\prod_j(2\beta_j^z-3),
\qquad
\prod_j\max(1,|\beta_j|)=\frac{\mathcal M(P_m)}2;
```

the resultant factor $2^z$ therefore cancels the leading-coefficient factor
$2^{-z}$ exactly. At $m=1$,

```math
V_1(z)=2\left(5^z-3\cdot2^{z-1}\right),
\qquad
\boxed{D\mid5^z-3\cdot2^{z-1}}.
```

**Proof.** For a legal coprime singleton, CRF-R38 and CRF-R39 give

```math
f_\delta(\gamma)\equiv0,
\qquad
P_m(\gamma)\equiv0
\pmod D,
```

while the canonical Knight unit satisfies

```math
\gamma^u\equiv2,
\qquad
2\gamma^z\equiv3
\pmod D.
```

For integral polynomials $F,G$, the Sylvester adjugate gives an integral
Bézout identity

```math
\operatorname{Res}(F,G)=A(X)F(X)+B(X)G(X)
```

for some $A,B\in\mathbb Z[X]$.  Apply this to
$(f_\delta,X^u-2)$ and $(P_m,2X^z-3)$, then evaluate at $\gamma$ in
$\mathbb Z/D\mathbb Z$.  This proves
$D\mid R_\delta(u)$ and $D\mid V_m(z)$.

The legal remainder range is $1\le\delta<z$, with
$m=z-\delta$, and the coprime AB strip has $z<u$.  Hence

```math
\deg f_\delta=\delta+1\le z<u,
\qquad
\deg P_m=m<z.
```

The polynomial $X^u-2$ is irreducible over $\mathbb Q$ by Eisenstein at
$2$, and $2X^z-3$ is irreducible by Eisenstein at $3$.  If either resultant
vanished, the corresponding irreducible polynomial would share a complex
root with, and therefore divide, the strictly lower-degree polynomial
$f_\delta$ or $P_m$.  This is impossible, proving both nonvanishing claims.

For any polynomial $F$, Landau's inequality gives
$\mathcal M(F)\le\|F\|_2$.  Since the three displayed coefficients of
$f_\delta$ are $1,-1,1$, and for $m\ge2$ the three displayed coefficients of
$P_m$ are $2,-2,-3$ at distinct degrees,

```math
\mathcal M(f_\delta)\le\sqrt3,
\qquad
\mathcal M(P_m)\le\sqrt{17}.
```

Let $d=\delta+1$ and let $\alpha_1,\ldots,\alpha_d$ be the roots of the monic
polynomial $f_\delta$.  The root-product formula and
$|\alpha^u-2|\le3\max(1,|\alpha|)^u$ give

```math
\begin{aligned}
|R_\delta(u)|
&=\prod_{i=1}^d|\alpha_i^u-2|\\
&\le3^d\mathcal M(f_\delta)^u\\
&\le3^{\delta+1+u/2}.
\end{aligned}
```

For $m\ge2$, let $\beta_1,\ldots,\beta_m$ be the roots of $P_m$.  Because
the leading coefficient of $P_m$ is $2$,

```math
V_m(z)=2^z\prod_{j=1}^m(2\beta_j^z-3),
\qquad
\prod_{j=1}^m\max(1,|\beta_j|)
=\frac{\mathcal M(P_m)}2.
```

Using $|2\beta^z-3|\le5\max(1,|\beta|)^z$ therefore yields

```math
\begin{aligned}
|V_m(z)|
&\le2^z5^m
\left(\frac{\mathcal M(P_m)}2\right)^z\\
&=5^m\mathcal M(P_m)^z\\
&\le5^m17^{z/2}.
\end{aligned}
```

Finally, $P_1(X)=2X-5$, so the same resultant product formula gives

```math
V_1(z)
=2^z\left(2(5/2)^z-3\right)
=2\left(5^z-3\cdot2^{z-1}\right).
```

Since $D=2^n-3^u$ is odd and $D\mid V_1(z)$, the factor $2$ is invertible
modulo $D$, proving the displayed $m=1$ divisibility. $\square$

### CRF-R44 — Complete coprime singleton exclusion

**Status: Proved for every coprime positive-denominator AB row. The finite
front is computer-assisted proved by an exact integer certificate; no
verified-basin import is needed.**

Index a height-one Knight support by $r\in\{1,\ldots,u-1\}$ and put

```math
m:=u-r-1\in\{0,\ldots,u-2\}.
```

Its boundary polynomial is

```math
Q_m(X)=2+X^m-X^{m+1}.
\tag{CRF-R44.1}
```

When $m\ge1$, full closure and $\gamma^u=2$ imply

```math
Q_m(\gamma)=0,
\qquad
F_m(\gamma)=0,
\qquad
F_m(X):=X^{u-m}-X+1.
\tag{CRF-R44.2}
```

Therefore

```math
D\mid\operatorname{Res}(Q_m,F_m).
\tag{CRF-R44.3}
```

The resultant is nonzero. Indeed, a common root $\alpha$ of $Q_m$ and $F_m$
would satisfy
$\alpha^u=\alpha^m(\alpha-1)=2$; the irreducible Eisenstein polynomial
$X^u-2$ would then divide the lower-degree polynomial $F_m$. Hadamard's
bound on the Sylvester matrix gives

```math
0<\left|\operatorname{Res}(Q_m,F_m)\right|
\le
6^{(u-m)/2}3^{(m+1)/2}
\le
\sqrt3(\sqrt6)^u.
\tag{CRF-R44.4}
```

CC-R11 and $n<2u$ give

```math
D>10^{-3}(2u)^{-13.3}3^u.
\tag{CRF-R44.5}
```

After raising the comparison between (CRF-R44.4) and (CRF-R44.5) to
the twentieth power, the exact integer inequality is

```math
3^{10u}
>
10^{60}3^{10}2^{10u}(2u)^{266}.
\tag{CRF-R44.6}
```

It holds at $u=489$, fails at $u=488$, and is increasing thereafter because

```math
3^{10}u^{266}>2^{10}(u+1)^{266}
\qquad(u\ge489).
\tag{CRF-R44.7}
```

For $m=0$, $Q_0(\gamma)=0$ gives $\gamma=3$ modulo $D$, hence

```math
D\mid3^u-2,
\qquad
D\mid2\cdot3^{z-1}-1.
\tag{CRF-R44.8}
```

The second divisibility uses $\gcd(D,3)=1$ after substituting
$2\gamma^z=3$.

The first divisibility is impossible when
$\varepsilon_{n,u}:=n-u\log_2 3\ge1$.  When
$0<\varepsilon_{n,u}<1$, one has $n=\lceil u\log_2 3\rceil$.  The exact
inequality $3^{70}<2^{111}$ gives

```math
u-z+1=2u-n+1>\frac{29u}{70}.
```

Consequently (CRF-R44.5) exceeds the second quantity in (CRF-R44.8) once

```math
3^{10(\lfloor29u/70\rfloor+1)}
>
2000^{10}(2u)^{133}.
\tag{CRF-R44.9}
```

Exact integer checks establish (CRF-R44.9) for the $70$ residue-class bases
$189\le u\le258$; the same sufficient inequality fails at $u=188$.
Advancing $u$ by $70$ preserves it because

```math
3^{290}u^{133}>(u+70)^{133}
\qquad(u\ge189).
\tag{CRF-R44.10}
```

It remains to check the finite front. The repository certificate exhausts
every coprime positive row with $u\le488$ and every legal rooted singleton:

```math
\begin{array}{rcl}
\text{rows}&=&30{,}112,\\
\text{legal singleton profiles}&=&7{,}741{,}675,\\
\text{full-}D\text{ hits}&=&0.
\end{array}
\tag{CRF-R44.11}
```

The computation uses exact Python integers and append-only row records. Its
reproducible implementation is
[`tools/probe_sdp_low_area_full_d.py`](../../../../../../tools/probe_sdp_low_area_full_d.py),
and the completed local report is
[`low_area_full_d_u488_family494_20260802_summary.md`](../../../../../../working_data/signed_descent_polygon/low_area_full_d_u488_family494_20260802_summary.md).
Equations (CRF-R44.6)--(CRF-R44.10) are certified by the same tool and its
focused tests. This completes both the nonterminal and terminal cases.
$\square$

**Earlier basin-conditional proof (retained as alternative provenance).** Put

```math
\lambda_3=\log_2 3,
\qquad
\sigma=\lambda_3-1,
\qquad
\theta=\delta/u,
\qquad
a=\log_2 5,
\qquad
b=\tfrac12\log_2 17.
```

For a hypothetical nontrivial positive cycle, the cycle-product identity and
the verified lower bound $x_i\ge2^{71}$ give

```math
0<\frac nu-\lambda_3
=\frac1u\sum_{i=1}^u\log_2\left(1+\frac1{3x_i}\right)
\le\log_2\left(1+\frac1{3\cdot2^{71}}\right).
```

In particular,

```math
\lambda_3<\frac nu<1.585.
```

Split at $\theta=0.451$. If $\theta\le0.451$, CRF-R43 gives

```math
|R_\delta(u)|
\le3^{\delta+1+u/2}
\le3\cdot2^{0.951n}.
```

If $\theta>0.451$ and $m\ge2$, use

```math
\log_2 5<2.322,\qquad
\tfrac12\log_2 17<2.044,\qquad
\lambda_3>1.5849.
```

Since $m/u<0.134$ and $z/u<0.585$,

```math
\frac{\log_2|V_m(z)|}{n}
<
\frac{2.322(0.134)+2.044(0.585)}{1.5849}
<
0.951.
```

For $m=1$,

```math
\frac{\log_2(5^z)}n
<
\frac{2.322(0.585)}{1.5849}
<
0.858.
```

Thus every coprime singleton phase has a nonzero necessary resultant bounded
by $3\cdot2^{0.951n}$. The explicit two-log bound CC-R11 gives

```math
D>10^{-3}n^{-13.3}2^n.
```

For $n\ge3423$,

```math
0.049n
>
13.3\log_2n+\log_2(3000),
```

because the inequality holds at $3423$ with margin greater than $0.0203$ bits
and its left-minus-right derivative is positive thereafter. Hence

```math
3\cdot2^{0.951n}
<
10^{-3}n^{-13.3}2^n
<
D,
```

contradicting CRF-R43 divisibility. Therefore no coprime cycle-compatible
singleton exists for $n\ge3423$.

For $n<3423$, the standalone cycle-length theorem CB-R8 applies: conditional
on the same Barina verification, no nontrivial positive cycle exists for any
$n\le114{,}208{,}327{,}603$. This covers the entire finite front.
$\square$

### CRF-R45 — Complete singleton-bridge exclusion

**Status: Proved.** No legal singleton bridge can encode a nontrivial positive
integer Collatz cycle.

*By the exact geometric-cofactor theorem CRF-R42 on noncoprime rows and the
direct resultant/certificate theorem CRF-R44 on coprime rows.*

**Proof.** CRF-R42 excludes every noncoprime singleton exactly. CRF-R44
excludes every coprime singleton. $\square$

**Earlier alternative repayment proof (basin-conditional).** CRF-R12 makes every legal singleton word
primitive. CRF-R42 excludes the noncoprime rows. In the coprime case,
Hercher's Corollary 29 and Bařina's verified-convergence limit give
$u>1.375\times10^{11}$ for any hypothetical nontrivial cycle, while
RBN-R9.5 excludes every coprime singleton above that threshold. This yields
the same complete conclusion without creating a second theorem label.

### CRF-R46 — Universal noncoprime geometric-cofactor gate

**Status: Proved for every legal canonical bridge.** Retain the notation of
CRF-R42 with $d=\gcd(n,u)>1$. For an arbitrary legal bridge $L$, put

```math
\Delta(L)=M_{u,z}-F(L)\in\mathbb Z_{\ge0}.
```

Since $S_d\mid D$ and $S_d\mid M_{u,z}$,

```math
\boxed{
D\mid F(L)
\Longrightarrow
S_d\mid\Delta(L).
}
```

Thus every noncoprime bridge family inherits an exact cancellation gate modulo
the geometric cofactor. CRF-R42 is the rank-one case in which
$\Delta(e_p)=\omega_p/2$ is a single $2$-$3$ monomial and cancellation is
impossible. At higher rank the gate remains exact, but sums of monomials may
cancel modulo $S_d$. $\square$

### CRF-R47 — Universal coprime bridge Laurent polynomial

**Status: Proved for every legal canonical bridge in a coprime row.** Assume
$\gcd(n,u)=1$, retain the CRF-R38 unit $\gamma$, and define

```math
r_t=tz-u\left\lfloor\frac{tz}{u}\right\rfloor
\in\{0,\ldots,u-1\}.
```

For a legal bridge $L$ with
$P(t)=\lfloor tz/u\rfloor-L_t$, define

```math
\mathcal P_L(Y)
=
\sum_{t=0}^{u-1}Y^{-(r_t+uL_t)}
\in\mathbb Z[Y,Y^{-1}].
```

Then

```math
\boxed{
F(L)
\equiv
\gamma^{n(u-1)}\mathcal P_L(\gamma)
\pmod D,
}
```

and, since $\gamma$ is a unit,

```math
\boxed{
D\mid F(L)
\Longleftrightarrow
\mathcal P_L(\gamma)\equiv0\pmod D.
}
```

**Proof.** Each numerator term has the form

```math
2^{t+P(t)}3^{u-1-t}
\equiv
\gamma^{u(t+P(t))+n(u-1-t)}
\pmod D.
```

The exponent is

```math
n(u-1)+uP(t)-zt
=n(u-1)-r_t-uL_t.
```

Summing and factoring the common unit gives the result. $\square$

CRF-R47 is a lossless one-variable arithmetic representation for every coprime
bridge, but it is not yet a useful low-degree obstruction: it has $u$ terms
before cancellations or structural compression. The singleton proof succeeds
because Knight reversal compresses its perturbation to two complementary
three-term polynomials. A higher-rank program must obtain comparable
compression or combine CRF-R47 with geometric/contact restrictions.

### CRF-R48 — Noncoprime block-loss and Fourier decomposition

Provenance for CRF-R48–CRF-R54:
[`constrained-rho-families-work-03.md`](../work/constrained-rho-families-work-03.md),
Entries 18–19.

**Status: Proved.** Let $d=\gcd(n,u)>1$ and write

```math
n=dn_0,
\qquad
u=du_0,
\qquad
z=dz_0,
```

with

```math
A=2^{n_0},
\qquad
B=3^{u_0}.
```

For the reduced mechanical row, put

```math
\omega_s^{(0)}
=
2^{s+\lfloor sz_0/u_0\rfloor}3^{u_0-1-s}.
```

For $t=ju_0+s$,

```math
\boxed{
\omega_{ju_0+s}
=
A^jB^{d-1-j}\omega_s^{(0)}.
}
```

Let $K^{(0)},\ldots,K^{(d-1)}$ be legal reduced bridges, each with endpoint
heights zero, and concatenate them by

```math
L_{ju_0+s}=K_s^{(j)}
\qquad
(0\le j<d,\ 0\le s<u_0).
```

Then $L$ is legal. Define

```math
\Delta_0(K)
=
\sum_{s=0}^{u_0-1}
\omega_s^{(0)}(1-2^{-K_s}).
```

The full loss decomposes exactly as

```math
\boxed{
\Delta(L)
=
\sum_{j=0}^{d-1}
A^jB^{d-1-j}\Delta_0(K^{(j)}).
}
```

Fix a baseline $K$, put

```math
\delta_j=\Delta_0(K^{(j)})-\Delta_0(K),
\qquad
\vartheta=AB^{-1}\pmod{S_d},
```

and recall

```math
S_d=\sum_{j=0}^{d-1}A^jB^{d-1-j}.
```

Since $\gcd(S_d,AB)=1$,

```math
\boxed{
S_d\mid\Delta(L)
\Longleftrightarrow
\sum_{j=0}^{d-1}\vartheta^j\delta_j
\equiv0\pmod{S_d}.
}
```

**Proof.** The floor identity

```math
\left\lfloor\frac{(ju_0+s)z}{u}\right\rfloor
=
jz_0+\left\lfloor\frac{sz_0}{u_0}\right\rfloor
```

gives the weight factorization. Periodicity of the mechanical gap word and
the zero endpoint heights make the concatenation legal. Splitting the loss
sum into its $d$ blocks proves the first boxed decomposition. Subtract the
common baseline contribution $S_d\Delta_0(K)$, factor the unit $B^{d-1}$
modulo $S_d$, and use $A^jB^{-j}=\vartheta^j$. $\square$

CRF-R48 removes an arbitrarily complicated common reduced background exactly.
The remaining arithmetic object is the defect polynomial
$\sum_j\delta_jY^j$ evaluated at $\vartheta$.

### CRF-R49 — Identical unit-cell defects over arbitrary repeated backgrounds

**Status: Proved.** Retain CRF-R48. Let $K$ be any legal reduced bridge and assume
$K+e_p$ is legal. For any nonempty proper subset
$E\subsetneq\{0,\ldots,d-1\}$, form $L$ using $K+e_p$ in the blocks indexed by
$E$ and $K$ in every other block. Then

```math
\boxed{S_d\nmid\Delta(L),}
```

and consequently

```math
\boxed{D\nmid F(L).}
```

Thus no such bridge encodes an integer cycle. The background $K$ and the
number of defective blocks may both have unbounded support and interval-token
count.

**Proof.** The reduced defect increment is

```math
\delta
=
\Delta_0(K+e_p)-\Delta_0(K)
=
\omega_p^{(0)}2^{-K_p-1}.
```

Legality of $K+e_p$ makes this an integer $2$-$3$ monomial, hence a unit
modulo $S_d$. CRF-R48 gives

```math
\Delta(L)
=
S_d\Delta_0(K)
+
\delta
\sum_{j\in E}A^jB^{d-1-j}.
```

All summands in $S_d$ are positive. Because $E$ is nonempty and proper,

```math
0
<
\sum_{j\in E}A^jB^{d-1-j}
<
S_d.
```

The proper subsum is nonzero modulo $S_d$; multiplication by the unit
$\delta$ preserves nonvanishing. CRF-R46 then excludes $D\mid F(L)$. $\square$

The one-defective-block theorem is the case $|E|=1$. The proper-subset
hypothesis is essential: changing every block merely replaces the repeated
background $K$ by the repeated background $K+e_p$.

### CRF-R50 — Coprime Knight-order endpoint derivative

**Status: Proved.** Assume $\gcd(n,u)=1$. Then

```math
r_t=tz\bmod u
```

permutes $\{0,\ldots,u-1\}$. Let $\pi$ be its inverse and define the
Knight-order height profile

```math
H_r=L_{\pi(r)}.
```

CRF-R47 becomes

```math
\mathcal P_L(Y)
=
\sum_{r=0}^{u-1}Y^{-r-uH_r}.
```

Partition $[0,u-1]$ into the maximal constant-height runs $[a_j,b_j]$, with
$H_r=h_j$ on the $j$th run. Then

```math
\boxed{
(1-Y^{-1})\mathcal P_L(Y)
=
\sum_j
\left(
Y^{-a_j-uh_j}
-
Y^{-(b_j+1)-uh_j}
\right).
}
```

Moreover,

```math
\gcd(\gamma-1,D)=1,
```

so evaluation at the Knight unit gives the lossless endpoint criterion

```math
\boxed{
D\mid F(L)
\Longleftrightarrow
\sum_j
\left(
\gamma^{-a_j-uh_j}
-
\gamma^{-(b_j+1)-uh_j}
\right)
\equiv0\pmod D.
}
```

If $\kappa_{\mathrm K}(L)$ is the number of maximal Knight-order plateaux,
the displayed endpoint sum has exactly $2\kappa_{\mathrm K}(L)$ signed tokens
before equal Laurent exponents are collected across cyclic closure.

**Proof.** Coprimality gives
$\gcd(z,u)=\gcd(n-u,u)=1$, so the residue ordering is a permutation. Reindex
CRF-R47. On a constant run, the finite geometric identity gives

```math
(1-Y^{-1})
\sum_{r=a_j}^{b_j}Y^{-r-uh_j}
=
Y^{-a_j-uh_j}-Y^{-(b_j+1)-uh_j}.
```

If a prime $q$ divided both $\gamma-1$ and $D$, then
$2\equiv\gamma^u\equiv1\pmod q$, impossible. Thus
$1-\gamma^{-1}$ is a unit modulo $D$, and CRF-R47 gives the criterion. $\square$

CRF-R50 is uniform in bridge-order support and interval-token count. Its
complexity parameter is Knight-order plateau count, not bridge-order rank.

### CRF-R51 — Legal low-rank caps and signed endpoint polynomials

**Status: Proved.** Assume $\gcd(n,u)=1$ and let

```math
\varnothing\ne J\subseteq\{1,\ldots,z-1\}.
```

Define

```math
L_t=\mathbf1_J(r_t).
```

Then $L$ is legal. Write the maximal interval decomposition

```math
J=\bigsqcup_{\nu=1}^{k}[a_\nu,b_\nu],
\qquad
B_*=1+\max J.
```

Define

```math
\boxed{
Q_J(X)
=
X^{B_*}
-
\sum_{\nu=1}^{k}X^{B_*-a_\nu}
+
\sum_{\nu=1}^{k}X^{B_*-b_\nu-1}.
}
```

Then

```math
\boxed{
D\mid F(L)
\Longleftrightarrow
Q_J(\gamma)\equiv0\pmod D.
}
```

The polynomial $Q_J$ is monic, has constant term $1$, degree
$B_*\le z$, and has exactly $2k+1$ nonzero coefficients, all in
$\{-1,1\}$. Equivalently, with

```math
A_J(X)=\sum_{r\in J}X^{B_*-1-r},
```

```math
Q_J(X)=X^{B_*}-(X-1)A_J(X).
```

**Proof.** A rise $L_t=0$, $L_{t+1}=1$ has
$r_{t+1}\in\{1,\ldots,z-1\}$. Since

```math
r_{t+1}=r_t+z-ua_t,
```

$a_t=0$ would give $r_t=r_{t+1}-z<0$. Hence $a_t=1$, proving bridge
legality. In Knight order, $H_r=\mathbf1_J(r)$. Since
$\gamma^{-u}=1/2$,

```math
\mathcal P_L(\gamma)
=
\sum_{r=0}^{u-1}\gamma^{-r}
-
\frac12\sum_{r\in J}\gamma^{-r}.
```

Using the full geometric sum and telescoping each interval gives

```math
2(1-\gamma^{-1})\mathcal P_L(\gamma)
=
1-
\sum_{\nu=1}^{k}
\left(\gamma^{-a_\nu}-\gamma^{-(b_\nu+1)}\right).
```

Multiply by the unit $\gamma^{B_*}$ and use CRF-R47 and CRF-R50. Maximal disjoint
intervals have distinct endpoints, so the displayed coefficients do not
cancel. The alternative form follows by telescoping
$(X-1)A_J(X)$ over the intervals. $\square$

The family is exponentially large as $J$ varies and includes subfamilies of
unbounded support, even though its Knight-order description is elementary.

### CRF-R52 — Complete coprime exclusion of one low-rank Knight interval

**Status: Proved conditional on the imported Barina $2^{71}$ basin.** Assume
$\gcd(n,u)=1$ and

```math
J=[a,b]\subseteq\{1,\ldots,z-1\}.
```

For the CRF-R51 bridge,

```math
Q_{a,b}(X)
=
X^{b+1}-X^{b+1-a}+1.
```

No such bridge encodes a nontrivial positive integer cycle.

**Proof.** Admissibility would give
$Q_{a,b}(\gamma)\equiv0\pmod D$ and $\gamma^u\equiv2\pmod D$. Hence

```math
D
\mid
R_{a,b}(u)
:=
\operatorname{Res}_X(Q_{a,b}(X),X^u-2).
```

This resultant is nonzero. Indeed, a common complex root $\alpha$ would be an
algebraic unit because $Q_{a,b}$ is monic with constant term $1$, whereas
$\alpha^u=2$ would make $2$ an algebraic unit.

The Euclidean resultant bound gives

```math
|R_{a,b}(u)|
\le
3^{u/2}5^{(b+1)/2}
\le
3^{u/2}5^{z/2}.
```

Put $r=n/u$. On the nontrivial-cycle cone
$\log_2 3<r<1.585$,

```math
\frac1n\log_2\left(3^{u/2}5^{z/2}\right)
=
\frac{\log_2 3+(r-1)\log_2 5}{2r}
<0.929.
```

Thus the resultant lies below the CRF-R44 envelope
$3\cdot2^{0.951n}$. CRF-R44's Rhin–Simons–de Weger comparison excludes
divisibility for $n\ge3423$, and the standalone cycle bound CB-R8 covers
$n<3423$. $\square$

The coprime and low-rank-cap hypotheses are essential to the proved scope.
CRF-R52 does not exclude arbitrary Knight-order intervals with $b\ge z$, nor does
it address the corresponding noncoprime family.

### CRF-R53 — Cyclotomic component gates for noncoprime multi-defects

**Status: Proved.** Retain CRF-R48 and put

```math
f(Y)=\sum_{j=0}^{d-1}\delta_jY^j,
\qquad
\Psi_d(Y)=1+Y+\cdots+Y^{d-1}.
```

For $e\mid d$, let

```math
\Phi_e(A,B)=B^{\varphi(e)}\Phi_e(A/B)
```

denote the homogeneous cyclotomic value. Then

```math
S_d
=
\prod_{\substack{e\mid d\\e>1}}\Phi_e(A,B),
\qquad
\Psi_d(\vartheta)\equiv0\pmod{S_d}.
```

If $S_d\mid\Delta(L)$, then for every $e\mid d$, $e>1$,

```math
\boxed{
\Phi_e(A,B)
\mid
\operatorname{Res}_Y(f(Y),\Phi_e(Y)).
}
```

Thus every nonzero component resultant is a necessary integer for
multi-defect cancellation. A zero resultant identifies an exact cyclotomic
cancellation pattern in the defect polynomial rather than an arithmetic size
obstruction.

For two nonzero defect coefficients $\delta_i,\delta_j$ with $i<j$ that are
units modulo $S_d$, put

```math
h=j-i,
\qquad
q=\frac{d}{\gcd(d,h)}.
```

Then $S_d\mid\Delta(L)$ implies the scalar condition

```math
\boxed{
S_d
\mid
\delta_j^q-(-1)^q\delta_i^q.
}
```

**Proof.** Since $B$ is a unit modulo every displayed modulus,
$B^{d-1}\Psi_d(A/B)=S_d$ gives $\Psi_d(\vartheta)=0\pmod{S_d}$.
CRF-R48 gives $f(\vartheta)=0\pmod{S_d}$. Modulo
$C_e=\Phi_e(A,B)$, the same element is a common root of $f$ and $\Phi_e$;
the standard resultant Bézout identity gives the component divisibility.

For two defects, divide
$\delta_i\vartheta^i+\delta_j\vartheta^j=0$ by the unit
$\delta_i\vartheta^i$. Since $\vartheta^d=1\pmod{S_d}$,
$(\vartheta^h)^q=1$. Raising
$\vartheta^h=-\delta_i\delta_j^{-1}$ to the $q$th power and clearing the unit
$\delta_j^q$ proves the scalar gate. $\square$

CRF-R53 is an exact architecture, not a general exclusion. Its next debt is to
bound a nonzero component resultant or classify the zero-resultant support
patterns.

### CRF-R54 — Low-rank-cap resultant and Mahler gates

**Status: Proved.** Retain CRF-R51. For every nonempty
$J\subseteq\{1,\ldots,z-1\}$, define

```math
R_J(u)
=
\operatorname{Res}_X(Q_J(X),X^u-2).
```

Then $R_J(u)\ne0$, and admissibility implies

```math
\boxed{D\mid R_J(u).}
```

If $J$ has $k$ rank intervals and $B_*=1+\max J$, then

```math
\boxed{
|R_J(u)|
\le
2^{B_*}(2k+1)^{u/2}.
}
```

If $\mathcal M(Q_J)$ denotes the multiplicative Mahler measure,

```math
\mathcal M(Q_J)
=
\prod_{Q_J(\alpha)=0}\max(1,|\alpha|),
```

then also

```math
\boxed{
|R_J(u)|
\le
3^{B_*}\mathcal M(Q_J)^u.
}
```

**Proof.** Nonvanishing is the algebraic-unit argument from CRF-R52, valid for
every monic $Q_J$ with constant term $1$. CRF-R51 supplies the modular common root
and hence the divisibility.

Let $R=2^{1/u}$. The roots of $X^u-2$ are $R\zeta$ with $\zeta^u=1$. A
nonempty cap has $z\ge2$; coprimality of $z$ and $u$, together with $z\le u$,
then gives $B_*\le z<u$. Discrete orthogonality and the $2k+1$ signed
coefficients give

```math
\frac1u\sum_{\zeta^u=1}|Q_J(R\zeta)|^2
=
\sum_m|[X^m]Q_J|^2R^{2m}
\le
(2k+1)R^{2B_*}.
```

Geometric-mean–quadratic-mean then yields

```math
|R_J(u)|
=
\prod_{\zeta^u=1}|Q_J(R\zeta)|
\le
(2k+1)^{u/2}R^{B_*u}
=
2^{B_*}(2k+1)^{u/2}.
```

Alternatively, if $\alpha$ runs over the $B_*$ roots of $Q_J$, then

```math
|\alpha^u-2|
\le
3\max(1,|\alpha|)^u.
```

Multiplication gives the Mahler bound. $\square$

For $k=1$, the first bound improves CRF-R52's exponent because, with $r=n/u$,

```math
\frac1n\log_2\left(2^z3^{u/2}\right)
=
\frac{r-1+\tfrac12\log_2 3}{r}
<0.870
```

on the cycle cone. For general $J$, the Mahler route would give an
asymptotic exclusion whenever

```math
B_*\log_2 3+u\log_2\mathcal M(Q_J)<(1-\epsilon)n
```

for some fixed $\epsilon>0$. At the worst cap edge $B_*=z$ and
$n/u<1.585$, this asks approximately for the strong uniform bound

```math
\mathcal M(Q_J)<1.5777.
```

No such uniform Mahler bound is currently proved. The coefficient-norm and
discrete-circle estimates alone close $k=1$ but not $k\ge2$ uniformly.

The fixed-$m$ recurrence-gcd program and a Layer 2 classification of
$\operatorname*{argmax}_{i\ne p}C_i^{(p)}$ are not required for singleton
closure. They may remain useful beyond singletons or for structural
interpretation.

For an optimized lower root $q$, define

```math
U_t=P_q(t)-\left\lceil\frac{tz}{u}\right\rceil\ge0,
\qquad
\chi_t=\left\lceil\frac{tz}{u}\right\rceil
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

Then

```math
\Delta_t=\chi_t+U_t+L_t,
```

and the imported extremal-pair identity becomes

```math
\widetilde F_q-2\widetilde F_r
=
\sum_{t=1}^{u-1}
\omega_t\left(2^{\chi_t+U_t}-2^{1-L_t}\right).
```

This paired $(L,U)$ form is supporting structural infrastructure.  Proving it
positive for every unresolved word is not a prerequisite for the canonical
rooted-loss band program.

## 5. Governing Problem

For a fixed row, define the attainable canonical loss spectrum

```math
\mathscr L_{u,z}
=
\left\{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma):
\boldsymbol\gamma\text{ is a legal canonically AB-rooted gap word}
\right\}.
```

The exact arithmetic target is

```math
\mathscr L_{u,z}
\cap
\left(M_{u,z}-D+2D\mathbb Z\right).
```

The program seeks structural descriptions of legal bridges and constrained
word families strong enough to prove nonattainment of that residue class, or
to reduce possible attainment to explicitly classified residual families.
Rotations are not separate arithmetic cases.  Primitivity, positivity,
exclusion of repetitions of the trivial cycle, and legal word realizability
remain explicit filters.
