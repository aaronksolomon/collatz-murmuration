# Constrained Word–$\rho$ Families — Results And Problem Space

Date: 2026-07-14  
Status: active standalone results file; established claims are labeled below

This document defines the canonical AB-rooted $\rho$ problem and records its
proved infrastructure.  It is an Integer Admissibility (IA) program: the
primary target is the arithmetic spectrum of constrained word families, not
the full $\rho$ local-ladder theorem.

## 1. Gap Words, Roots, And Translation Numerators

Let

```math
g=(g_0,\ldots,g_{u-1})\in\mathbb Z_{\ge0}^u,
\qquad
z=\sum_i g_i,
\qquad
n=u+z,
```

encode the numbers of zero steps following the successive odd steps of a
cyclic parity word.  Throughout the positive-denominator problem,

```math
D=2^n-3^u>0.
```

For a chosen odd-step root $i$, let $F_i(g)$ be the translation numerator and
$P_i(t)$ the accumulated zero count across the first $t$ odd steps.  Then

```math
F_i(g)
=
\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
```

and adjacent odd-step roots satisfy

```math
2^{g_i+1}F_{i+1}=3F_i+D.
```

The rotation-invariant local-ladder quantity is

```math
R(g)=\min_iF_i(g).
```

This program instead uses one canonical AB-floor root for its primary
arithmetic coordinate.

## 2. Imported Classical And Repository Foundations

### F1 — Lagarias rational-cycle theorem

**Status: Imported proved theorem.**  For every parity vector with $D\ne0$,
there is a unique associated rational cycle, and a rooted coordinate is the
corresponding numerator divided by $D$.  The reduced denominator is
$D/\gcd(D,F_i)$.

Source: Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$
problem,” *Acta Arithmetica* **56** (1990), 33–53, Theorem 2.1 and its
denominator discussion, [doi:10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53).
See also [`../../cycle-bounds/cycles.md`](../../cycle-bounds/cycles.md).

### F2 — Integer-cycle criterion and rotation invariance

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
3x_i+1=2^{g_i+1}x_{i+1},
```

with $x_{i+1}$ odd, so $v_2(3x_i+1)=g_i+1$.  One-root divisibility therefore
supplies the complete parity realization, not only a necessary test.  This is
the gap-root form of the classical Lagarias criterion already indexed in
[`../../theory-result-index.md`](../../theory-result-index.md).

### F3 — Cyclic Smith normal form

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
obstruction, not a new obstruction beyond F1–F2.  Source:
[`../../cycle-bounds/cyclic-matrix-lattice-program.md`](../../cycle-bounds/cyclic-matrix-lattice-program.md).

### F4 — Canonical AB-floor root

**Status: Imported repository result.**  Let the centered gap walk be rooted
at a cyclic maximum.  Every maximum-walk root $r$ obeys

```math
P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor
\qquad(0\le t\le u).
```

When there are several such roots, use the deterministic tie-break

```math
r_{\mathrm{AB}}(g)
\in
\arg\min_{S_i=\max S}F_i.
```

Any fixed maximum-root tie-break is arithmetically lossless by F2; this choice
maximizes visible canonical rooted AB loss within the upper plateau.

### F5 — Mechanical trough identity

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
M_{u,z}=R(g_{\mathrm{AB}})=\rho_{\min}(w_A),
\qquad
m_A=\frac{M_{u,z}}D.
```

Source: [`../../ab-minimax/ab-minimax-proof.md`](../../ab-minimax/ab-minimax-proof.md),
Lemma 5 and Proposition 6, together with the odd-step gap representation in
Section 1 above.

### F6 — Minimal-cycle primitive reduction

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
R12 below.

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

### R1 — Exact rooted defect formula

**Status: Proved.**

```math
F_{r_{\mathrm{AB}}}(g)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
```

and the canonical rooted AB loss is

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
:=
M_{u,z}-F_{r_{\mathrm{AB}}}(g)
=
\sum_{t=0}^{u-1}\omega_t\left(1-2^{-L_t}\right).
```

**Proof.** Substitute
$P_{r_{\mathrm{AB}}}(t)=\lfloor tz/u\rfloor-L_t$ into the rooted numerator
formula term by term.

### R2 — Separable discrete convexity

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

### R3 — Weighted support bounds

**Status: Proved.**  If $L_t\ge h$ on a phase set $I$, then

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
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

### R4 — Exact rooted-loss congruence

**Status: Proved from F2 and R1.**  Integer admissibility of the necklace is
equivalent to

```math
D\mid F_{r_{\mathrm{AB}}}(g)
\quad\Longleftrightarrow\quad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)\equiv M_{u,z}\pmod D.
```

Because both $D$ and $F_{r_{\mathrm{AB}}}$ are odd, the quotient is odd and
the sharper equivalent form is

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
\equiv
M_{u,z}-D
\pmod{2D}.
```

Positive canonical rooted AB loss alone is not an exclusion.  The arithmetic question is
whether a legal canonical loss can attain this one residue class.

### R5 — Injectivity of canonical rooted AB loss

**Status: Proved from the Lagarias rational-cycle framework.**  At fixed
$(n,u)$, the map from canonically rooted words to
$\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)$ is injective.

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

### R6 — Exact legal maximum-rooted bridge language

**Status: Proved.**  Define the mechanical increments

```math
a_t=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor.
```

The bridge and rooted gap word determine one another by

```math
\boxed{g_t=a_t+L_t-L_{t+1}.}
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
obtain the boxed inverse.  The displayed step inequality is exactly $g_t\ge0$,
and telescoping gives $\sum_tg_t=\sum_ta_t=z$.  Conversely these facts recover
a nonnegative gap word and its prefix sums.  Nonnegativity of $L$ says
$P(t)\le\lfloor tz/u\rfloor$, equivalently the centered prefix walk never
rises above its value at the chosen root, so the root is a cyclic maximum.
$\square$

In the IA AB strip, $0<z/u\le1$, hence $a_t\in\{0,1\}$.  Legal bridges are
nonnegative Sturmian-clock excursions: they cannot rise at a zero phase, may
rise by at most one at a one phase, and may make an arbitrary downward jump
consistent with nonnegative gaps.  This theorem does not impose primitivity or
the canonical minimum-$F$ tie-break among several maximum roots.

### R7 — Universal isolation and support walls

**Status: Proved from R1 and R3.**  Put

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

By F5 and $R(g)\le F_r(g)$,

```math
m_A-m(g)
=\frac{M_{u,z}-R(g)}D
\ge\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}D.
```

Thus if $\Lambda_{n,u}-1<1/12$, every non-AB necklace lies more than one integer
unit below $m_A$; in particular the exact AB floor-preserving window contains
only the AB mechanical necklace.

### R8 — Exact laminar interval-token decomposition

**Status: Proved.**  Expanding each dyadic height contribution gives

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.
}
```

**Proof.**  Substitute
$1-2^{-L_t}=\sum_{h=1}^{L_t}2^{-h}$ into R1 and interchange the finite sums.
$\square$

Because $L_0=L_u=0$, every level set $\{t:L_t\ge h\}$ is a disjoint union of
ordinary intervals $[p,q)$.  For a unit interval $L=\mathbf 1_{[p,q)}$, R6
shows that the mechanical gaps change only at the two boundaries:

```math
g_{p-1}-a_{p-1}=-1,
\qquad
g_{q-1}-a_{q-1}=+1.
```

Therefore every legal bridge is a legal laminar family of directed zero
transfers, and its loss is the exact additive syndrome of interval tokens with
weights

```math
2^{-h}\sum_{t\in[p,q)}\omega_t.
```

The individual token weights are dyadic rationals; legality makes their total
the integral loss in R1.

### R9 — Unrestricted rooted rank-one minimum

**Status: Proved.**  Over all nonzero legal maximum-rooted bridges,

```math
\boxed{
\min_{L\ne0}\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\min_{\substack{1\le p<u\\a_{p-1}=1}}\frac{\omega_p}{2}.
}
```

**Proof.**  Let $p$ be the first positive phase of a nonzero legal bridge.
Then $L_{p-1}=0$, and R6 forces $L_p=1$ and $a_{p-1}=1$.  Its phase-$p$
contribution alone is at least $\omega_p/2$.  Conversely, for every phase with
$a_{p-1}=1$, the singleton bridge $L=e_p$ satisfies the R6 constraints and
has exact loss $\omega_p/2$.  Minimizing proves the claim. $\square$

Primitivity of every legal singleton is established separately in R12.  This
theorem does not assert that a minimizing singleton is the representative
selected by the canonical maximum-plateau tie-break; C2 certifies that
stronger statement only in its stated finite range.

### R10 — Scaling and band-depth laws

**Status: Proved from F5 and R7.**  Define

```math
S_u(\Lambda_{n,u})
=\sum_{t=0}^{u-1}\Lambda_{n,u}^{t/u}
=\frac{\Lambda_{n,u}-1}{\Lambda_{n,u}^{1/u}-1}.
```

The weight bounds give

```math
\frac B2S_u(\Lambda_{n,u})<M_{u,z}\le BS_u(\Lambda_{n,u}),
```

and F5 therefore gives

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
$j\in\mathbb Z_{\ge0}$.  R7 then gives the band-depth/support law

```math
\boxed{
s<12(\Lambda_{n,u}-1)(\alpha_{u,z}+2j).
}
```

This is a necessary complexity bound at each arithmetic band, not a claim
that any band is attained.

### R11 — Exact one-interval and two-token syndromes

**Status: Proved for legal maximum-rooted bridges.**  For
$1\le p<q\le u$, put

```math
W[p,q)=\sum_{t=p}^{q-1}\omega_t.
```

The unit-interval bridge $L=\mathbf 1_{[p,q)}$ is legal exactly when
$a_{p-1}=1$.  Its gap perturbation, loss, and integer-admissibility condition
are

```math
g_{p-1}=a_{p-1}-1,
\qquad
g_{q-1}=a_{q-1}+1,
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
components across all positive level sets in R8.  Every rank-two legal bridge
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

**Proof.**  For a unit interval, every R6 step inequality is automatic except
the rise from $L_{p-1}=0$ to $L_p=1$, which is equivalent to $a_{p-1}=1$.
The inverse formula in R6 gives the two boundary perturbations, and R8 gives
the loss.  Multiplying the R4 congruence by two gives the modulus-$4D$
condition.  Factoring the displayed weights and using
$t+\lfloor tz/u\rfloor=\lfloor tn/u\rfloor$ proves the mechanical-factor
formula.

For token rank two, the two components are either distinct components of the
first level set or one component at each of the first two levels.  In the
first case they are strictly disjoint; touching intervals would be one
component.  In the second they are nested, and their left endpoints are
strictly separated because the binary-increment strip forbids a rise of two
in one step.  Conversely, the stated endpoint and rise conditions satisfy R6.
R8 gives the two loss formulas.  Multiplication of R4 by two or four gives the
stated integral congruences. $\square$

R11 classifies the unrestricted legal maximum-rooted families.  The canonical
maximum-plateau tie-break remains an additional filter; R12 closes
primitivity for the singleton subfamily only.  No syndrome is asserted to be
attainable merely because it meets its congruence.

### R12 — Every legal singleton bridge is primitive

**Status: Proved.**  If $L=e_p$ is a legal singleton bridge, then its rooted
gap word is primitive.  Consequently its cyclic parity word is primitive.

**Proof.**  Legality gives $a_{p-1}=1$, and R6 gives

```math
g-a=-e_{p-1}+e_p
```

with indices understood modulo $u$.  Put $d=\gcd(u,z)$,
$u=du_0$, and $z=dz_0$.  The mechanical increment word $a$ has period $u_0$.

Suppose $g$ had a nontrivial repetition number $k>1$.  Then $k$ divides both
the number $u$ of gap slots and their total sum $z$, hence $k\mid d$.  Its
period length $v=u/k$ is therefore a multiple of $u_0$, so $a$ is also
$v$-periodic.  It would follow that $g-a$ is $v$-periodic.  But a nonzero
$v$-periodic vector repeats each signed entry $k$ times, whereas
$-e_{p-1}+e_p$ contains exactly one $-1$ and one $+1$.  This is impossible.
Thus $g$ is primitive.  Repetition of a cyclic binary parity word would induce
the same repetition of its odd-step gap word, so the parity word is primitive
as well. $\square$

R12 removes primitivity from the rank-one refinement debt.  R13 next resolves
the fixed minimum-$F$ tie-break when a singleton necklace has more than one
maximum-walk root.

### R13 — Exact canonical rerooting of singleton bridges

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

R13 closes the singleton plateau-selection debt.  It does not by itself prove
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
$g=(1)$ at $(n,u,z)=(2,1,1)$.

The computation also confirms R5 on all $608$ records and finds one zero-loss
necklace in each row.  These finite facts are an implementation and
low-order structural audit, not an asymptotic cycle exclusion.  Artifacts:
[`working_data summary`](../../../../working_data/constrained_rho_families/canonical_floor_loss_n12_20260714.md),
[`necklace records`](../../../../working_data/constrained_rho_families/canonical_floor_loss_records_n12_20260714.csv),
and
[`row summaries`](../../../../working_data/constrained_rho_families/canonical_floor_loss_rows_n12_20260714.csv).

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
[`extended census`](../../../../working_data/constrained_rho_families/canonical_floor_loss_n18_20260714.md),
[`low-loss summary`](../../../../working_data/constrained_rho_families/low_loss_templates_n18_20260714.md),
[`top-five records`](../../../../working_data/constrained_rho_families/low_loss_top5_n18_20260714.csv),
and
[`template families`](../../../../working_data/constrained_rho_families/low_loss_families_n18_20260714.csv).

## 4. Root Competition And Paired AB Defects

Although rotations are redundant for divisibility, they remain informative
for extremal structure.  There is an exact decomposition

```math
M_{u,z}-R(g)
=
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g)
+
\left(F_{r_{\mathrm{AB}}}(g)-R(g)\right).
```

The first term is visible canonical rooted AB loss; the second is root
competition.  The arithmetic program needs only the canonical numerator,
while RLL and near-extremal classification may still use the second term.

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
A_q-2A_r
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
\Delta_{\mathrm{AB}}^{\mathrm{root}}(g):
g\text{ is a legal canonically AB-rooted gap word}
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
