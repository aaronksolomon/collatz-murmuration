# Rotation codings and common rational denominators

Date: 2026-11-20. **DRAFT integration candidate, not canonical or adopted.**
The source proofs are independently reviewed; this assembled text still requires
independent semantic review. Proposed destination:
`direct-exclusion/actual-orbit-packing/results/rotation-denominator-results.md`.
This candidate follows the [results-file standard](https://github.com/aaronksolomon/Collatz_Project/blob/d05f3eaa31fe871a5de859842b07b51ef892c84c/docs/research/results-file-standard.md).
Proposed labels RDN-R1–R4 are not active canonical result IDs.

The domain is closed positive rational shortcut orbits, across variable rows.
No arbitrary cycle is asserted to have the coding form below. No basin,
verified-cycle-length floor, Paper 173, or EXT-1 assumption enters these bounds.

## Common Result Context

Let $w=(w_0,\ldots,w_{n-1})$ be a primitive nonconstant binary word of
least period $n\ge2$, with $u=\sum_jw_j$ and $D=2^n-3^u>0$.
The shortcut branches on odd-denominator rationals are $T_0(x)=x/2$ and
$T_1(x)=(3x+1)/2$; parity is reduction modulo two in $\mathbb Z_{(2)}$.
Write $\sigma$ for left rotation and $s_j=\sum_{i<j}w_i$.
In this file only, $q$ denotes the reduced rational denominator, not a sheet count.

```math
T_w(x)=\frac{3^ux+\rho(w)}{2^n},\quad
\rho(w)=\sum_{j:w_j=1}2^j3^{u-1-s_j},\quad
x_j=\frac{\rho(\sigma^jw)}{D},\quad
q=\operatorname{den}(w)=\frac{D}{\gcd(D,\rho(w))}.
\tag{RDN-C1}
```

Let $m=\min_jx_j$, $M=\max_jx_j$, and let $p_w(\ell)$ count length-$\ell$
factors of the complete periodic extension for integer $\ell\ge1$, including
seam-crossing factors.
Set

```math
\alpha=\log_2 3,\quad C=\frac{u2^n}{3D},\quad
F_j=s_j-(u/n)j,\quad F_{j+n}=F_j,\quad
H=\max_jF_j-\min_jF_j.
\tag{RDN-C2}
```

RDN-R2's first bound holds for every word in this common context. The
rotation-coding clauses and RDN-R3/R4 additionally assume

```math
w_j=\mathbf1_B([aj+c]_n),\quad 1\le a<n,\quad\gcd(a,n)=1,
\quad B\subset\mathbb Z/n\mathbb Z
\text{ has at most two nonempty cyclic components}.
\tag{RDN-C3}
```

The counts $(n,u)$ need not be coprime. Use the canonical continued fraction
$a/n=[0;a_1,\ldots,a_t]$ with $a_t\ge2$, and $K=\sum_{i=1}^t a_i$.
Here $t$ counts digits, not odd steps. The coding step is $a$; its unit
mismatch shift is $a^{-1}\pmod n$.

## Imported foundations and attribution

**Finite Denjoy–Koksma/Ostrowski inequality — Imported proved, scoped.**
For a mean-zero function $f$ on $\mathbb Z/n\mathbb Z$, define
$\operatorname{Var}(f)=\sum_{r\bmod n}|f(r+1)-f(r)|$.
For the unit rotation $a$ above, all starts $c$ and $0\le N<n$,

```math
\left|\sum_{j=0}^{N-1}f([aj+c]_n)\right|
\le(K-1)\operatorname{Var}(f).
\tag{RDN-I1}
```

The source is Armstrong project's [DK height proof §§1–2 and generic finite
lemma](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/denjoy-koksma-height-bound/README.md):
proper-convergent block sums cost at most the cyclic variation, and Ostrowski
digits total at most $K-1$. Only this generic mean-zero statement is imported,
not its odd-cycle height formula. No Lean compilation is claimed here.

**Power separation — Imported proved.** Jeffrey C. Lagarias, *Ternary Expansions
of Powers of 2*, arXiv:math/0512006v4 (11 July 2008), Lemma 2.2(1), printed p.10,
equation (2.4), gives for all integers $p$ and $b\ge1$,

```math
\left|\log_3 2-\frac pb\right|\ge\frac1{1200b^{14.3}}.
\tag{RDN-I2}
```

[Primary version](https://arxiv.org/pdf/math/0512006v4). This established
linear-form estimate, attributed there to Rhin through Simons–de Weger, is used
only for RDN-R4's simplified rate and consequences, not its determinant-sensitive
inequality. With $v=n\log_3 2-u>0$, concavity gives
$1-3^{-v}\ge2v/3$ for $0<v\le1$; for $v\ge1$ use $1-3^{-v}\ge2/3$.
Thus

```math
\frac D{2^n}\ge\frac1{1800n^{13.3}},\qquad
C\le600u n^{13.3}<600n^{14.3}.
\tag{RDN-I3}
```

The repetition/phase architecture in RDN-R3 is a proved shortcut transfer of
Armstrong project's [inverse-CF proof §§7–10](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/four-mismatch-inverse-continued-fraction-bound/README.md).
Its earlier EXT-1-dependent exclusions are not premises. The [Fibonacci four-arc
result, template (T)](https://github.com/stgoa/collatz/blob/84e24fc77d8e2a58c9603b390c0e6e71eaa9c0be/areas/cycles/results/fibonacci-four-arc-spike-denominator-growth/README.md)
is close prior for combining factor counts, discrepancy and denominator growth.
No global priority or exhaustive literature-novelty claim is made.

<a id="rdn-r1"></a>
## RDN-R1 — Native common denominator and exact coding family

**Status:** Proved in reviewed sources; assembled wording pending review/adoption.
All $x_j$ are positive native rational states, distinct at least period, with
common reduced denominator $q$. Clearing it gives distinct positive integers
$z_j=qx_j$ with branches $z/2$ and $(3z+q)/2$. In particular $q=1$ is precisely
ordinary integer realization. The coding condition RDN-C3 is equivalent to

```math
\min_{\substack{1\le h<n\\\gcd(h,n)=1}}
\#\{j:w_j\ne w_{j+h}\}\le4.
\tag{RDN-R1.1}
```

**Proof.** Affine concatenation gives
$2\rho(\sigma w)=3^{w_0}\rho(w)+w_0D$ and the corresponding relation at every
rotation. The first numerator term is odd exactly when the first bit is one;
all later terms are even. Since $\gcd(D,6)=1$, all phases have their indicated
parities and identical numerator gcd with $D$. Thus they are one native closed
orbit with denominator $q$. Equality of two proper phase states would, by
determinism, give a shorter word period.

For a coding step $a$, the shift $h=a^{-1}$ advances coding phase by one.
Its Hamming mismatch count is twice the number of cyclic components of $B$.
Conversely, reading $w_{hk}$ around the residue circle for a unit $h$ gives a
coding set with exactly half that many components, with step $a=h^{-1}$.
Nonconstancy excludes zero mismatches for a unit shift. ∎

**Scope.** These are shortcut mismatches. Sampling odd states instead uses
exponents $e_i\ge1$, expanding by $e_i\mapsto10^{e_i-1}$; mismatch counts do
not transfer unchanged. Repeated presentations must first be reduced to least
period; both numerator and determinant acquire the same repetition factor,
so repeating a presentation cannot improve its reduced denominator.

<a id="rdn-r2"></a>
## RDN-R2 — Discrepancy-sensitive packing

**Status:** Proved in reviewed sources; assembled wording pending review/adoption.
**Bound Result.** In the common context,

```math
M<C3^H,\qquad p_w(\ell)<n\ \Longrightarrow\ q>\frac{2^\ell}{C3^H}.
\tag{RDN-R2.1}
```

For RDN-C3, additionally

```math
p_w(\ell)\le\min(n,4\ell),\qquad H\le4(K-1).
\tag{RDN-R2.2}
```

**Proof.** Every rotated prefix has centered count at least $-H$. Writing
$\Lambda=2^n/3^u>1$, each term in the numerator sum satisfies
$2^j3^{-s_j}=\Lambda^{j/n}3^{-F_j}<\Lambda3^H$ for $j<n$.
Summing the $u$ terms gives $M<C3^H$. If two distinct phases have the same next
$\ell$ parity bits, the difference of their integer numerators over denominator
$q$ is a nonzero multiple of $2^\ell$: compose the common affine branches and
use coprimality of powers of two and three. This difference is smaller than
$qM$, proving the strict bound.

For RDN-C3 each of the $\ell$ letters introduces at most four translated
boundary points around the coding circle, proving the factor bound.
Apply RDN-I1 to $f=\mathbf1_B-u/n$, whose cyclic variation is at most four.
The difference of any two centered prefix values is itself a sum over one
cyclic interval of time, so its absolute value is at most $4(K-1)$, with no
additional factor two. ∎

<a id="rdn-r3"></a>
## RDN-R3 — Integer repetition controls inverse continued-fraction cost

**Status:** Proved in reviewed sources; assembled wording pending review/adoption.
**Bound Result.** Under RDN-C3, put $L=qm$ and $Y=\log_2(L+q)$. Then

```math
K<27t+64Y,\qquad t\le2\log_2n+1.
\tag{RDN-R3.1}
```

**Proof.** The following is the shortcut-clock transfer, with the common
integer denominator retained throughout.

### Repeated blocks

Clear the common denominator: $z_i=qx_i$ are distinct positive integers, $q$ is odd, and their actual branches are

```math
z_{i+1}=
\begin{cases}
z_i/2,&w_i=0,\\
(3z_i+q)/2,&w_i=1.
\end{cases}
```

Both branches satisfy

```math
z_{i+1}+q\le\tfrac32(z_i+q). \tag{RDN-R3.2}
```

Suppose a proper binary block of length $Q<n$, with $v$ ones, repeats $N\ge1$ times consecutively. At its cuts put $d_i=z^{(i+1)}-z^{(i)}$. Repeated affine composition gives

```math
d_{N-1}=\frac{3^{v(N-1)}}{2^{Q(N-1)}}d_0.
```

The numerator and denominator powers are coprime, so $2^{Q(N-1)}\mid d_0$. Primitivity makes $d_0\ne0$: equality after a proper block would give a shorter deterministic cycle. With $\alpha=\log_2 3$ and $Y_0=\log_2(z^{(0)}+q)$,

```math
2^{Q(N-1)}\le|d_0|<(3/2)^Q(z^{(0)}+q),
```

and therefore

```math
NQ<Y_0+\alpha Q,\qquad
\log_2(z^{(N)}+q)<\alpha Y_0+\alpha(\alpha-1)Q. \tag{RDN-R3.3}
```

For fixed $Q$, write $Z=\log_2(z+q)+\alpha Q$. The repeated segment has length less than its entering $Z$ and satisfies $Z_{\rm out}<\alpha Z_{\rm in}$.

**Discussion.** This is the arithmetic input used by the phase-prefix argument. In its odd clock, positive valuations give at least one denominator factor 2 per arrow. Here every shortcut arrow gives exactly one. The power of 3 counts $v$, not $Q$, but coprimality is all the divisibility step needs. All-zero or contracting blocks are allowed. No growth-sign hypothesis has been silently transferred.

### Coding boundaries

Let $L=\min z_i$ and $Y=\log_2(L+q)$. For every proper rational phase

```math
1\le Q<n,\quad \gcd(p,Q)=1,\quad Qa-pn=\pm j,\quad j\ge1,
```

we claim

```math
n<16jY+27jQ. \tag{RDN-R3.4}
```

If $jQ\ge n$, this is immediate. Otherwise start the chronological word at its actual minimum and consider its first $\lfloor n/Q\rfloor$ complete $Q$-blocks. Their starting coding phases advance by $\pm j$.

A block at phase $\theta$ has letters $\mathbf1_B(\theta+as)$ for $0\le s<Q$. Each coding boundary supplies one family of $Q$ change points. In a family the points are a uniform $Q$-grid, since $\gcd(p,Q)=1$, perturbed over a range less than $j$. Their cyclic spacing is therefore at least $n/Q-j>0$. There are at most four families.

If a fifth change of actual block pattern occurs, choose one crossed boundary event for each of the first five changes. Assign each event to the half-open interval between successive unwrapped phases, avoiding double counting at a cut. Place discrete coding cuts at half-integers so that integer phases never lie on a cut; this treats either orientation. Two chosen events belong to the same family. If the fifth change occurs after $r_5$ phase steps, then

```math
r_5j\ge n/Q-j,\qquad r_5Q\ge n/j-Q.
```

The prefix before that fifth change consequently has at most five constant block regimes and length at least $n/j-Q$. If fewer than five changes occur, use all complete blocks. Their length is greater than $n-Q\ge n/j-Q$, and again there are at most five regimes.

Every regime repeats one actual proper $Q$-block. Apply the repeated-segment estimate successively. The total prefix length is less than

```math
(1+\alpha+\alpha^2+\alpha^3+\alpha^4)(Y+\alpha Q).
```

Since $\alpha<8/5$, the geometric sum is less than 16 and its product with $\alpha$, plus one, is less than 27. Comparison with $n/j-Q$ proves the phase estimate. The actual word, minimum and integer states are retained throughout.

### Proper convergents

Write the canonical continued fraction $a/n=[0;a_1,\ldots,a_t]$, with last digit at least two, and $K=\sum a_i$. For each digit use its preceding convergent $p/Q$, including $0/1$ at the first digit, and put $j=|Qa-pn|$. The continuant split gives

```math
n\ge a_iQj.
```

Combining with the phase estimate yields $a_i<27+16Y/Q$. The denominators satisfy $Q_{i+2}\ge2Q_i$, so their reciprocal sum is less than four, including the possible two initial denominators 1. Also $t\le2\log_2n+1$. Therefore

```math
K(a/n)<27t+64Y,\qquad t\le2\log_2n+1. \tag{RDN-R3.5}
```

This is the source's inverse-CF mechanism in the exact clock needed here: the unit mismatch shift is $h=a^{-1}$, and its inverse is the same $a$ appearing in the direct discrepancy bound RDN-R2.2.


∎

<a id="rdn-r4"></a>
## RDN-R4 — Effective denominator growth throughout the two-interval family

**Status:** Proved in reviewed sources; assembled wording pending review/adoption.
**Bound Result.** Under RDN-C3, for $n\ge5$ and
$\ell=\lfloor(n-1)/4\rfloor$,

```math
(1+256\alpha)\log_2q>
\ell-\log_2C-108\alpha t+4\alpha-256\alpha\log_2(C+1).
\tag{RDN-R4.1}
```

Using only the additional power-separation import RDN-I2, for all $n\ge2$,

```math
q>\frac{2^{n/1643-11}}{n^{16}}.
\tag{RDN-R4.2}
```

**Proof.**
Put

```math
C=\frac{u2^n}{3D},\qquad z=\log_2q,\qquad
\ell=\left\lfloor\frac{n-1}{4}\right\rfloor.
```

The product identity gives $m=x_{\min}<C$. Indeed,

```math
1-\frac{3^u}{2^n}
=1-\prod_{\text{odd inputs }x_i}\left(1-\frac1{3x_i+1}\right)
\le\sum_{\text{odd inputs }x_i}\frac1{3x_i+1}
\le\frac{u}{3m+1}<\frac{u}{3m}.
```

Since $L=qm$,

```math
Y=\log_2(L+q)<z+\log_2(C+1). \tag{RDN-R4.3}
```

RDN-R2.1 gives $M<C3^H$, while capacity for $n\ge5$ gives $qM>2^\ell$. Hence

```math
z>\ell-\log_2C-\alpha H. \tag{RDN-R4.4}
```

Use the finite DK bound $H\le4(K-1)$, followed by RDN-R3.1 and the preceding minimum bound:

```math
H<108t+256z+256\log_2(C+1)-4. \tag{RDN-R4.5}
```

Consequently

```math
\boxed{
(1+256\alpha)\log_2q>
\ell-\log_2C-108\alpha t+4\alpha
-256\alpha\log_2(C+1).
} \tag{RDN-R4.6}
```

**Discussion.** This determinant-sensitive inequality combines both continued-fraction regimes. A large $K$ cannot be assigned freely to evade the height estimate: it requires long repetitions, whose integer lattice cost includes the very denominator being bounded.

For RDN-R4.2, the classical estimate gives

```math
C\le600u n^{13.3}<600n^{14.3},\qquad
\log_2C,\ \log_2(C+1)<10+15\log_2n.
```

Combine $-108\alpha t+4\alpha=-\alpha(108t-4)$ before using $\alpha<8/5$, and use $z\ge0$, $t\le2\log_2n+1$. Then

```math
2053z>5\ell-32523\log_2n-21362
\ge\tfrac54n-32523\log_2n-21367.
```

Finally,

```math
\frac5{8212}>\frac1{1643},\quad
\frac{32523}{2053}<16,\quad
\frac{21367}{2053}<11
```

give $z>n/1643-16\log_2n-11$, proving RDN-R4.2. For $n=2,3,4$ its right-hand side is below one and $q\ge1$, so those cases require no empty-factor convention.

∎

### Consequences and scope

**Bound Result.**

The entire primitive entry family has an explicit denominator-growth bound. There is no remaining large-discrepancy exception in this comparison. Moreover $x_{\min}<C<600n^{14.3}$, so RDN-R4.2 implies the separate minimum-scale consequence on this family: along $x_{\min}\to\infty$, necessarily $n\to\infty$, while $\log q=\Omega(n)$ and $\log x_{\min}=O(\log n)$; hence
$\log q/\log x_{\min}\to\infty$.

For an integer cycle in this class, RDN-R4.2 forces

```math
\frac n{1643}<16\log_2n+11.
```

In particular $n<2^{19}$: at $2^{19}$ the left side exceeds 319 while the right side is 315, and the difference increases thereafter, since
$\log_2(1+1/n)<2/n$ and $n>32\cdot1643$.
This is a scoped finite-period consequence, not a new global Collatz cycle bound or a check of all smaller periods. The theorem's main payload is the denominator rate and its mechanism.


## Open boundary and source map

The result controls only the stated finite unit-rotation coding family. It does
not force a generic cycle into that family, exclude every denominator-one word
below the stated period restriction, or provide an effective theorem for all
languages with linear factor complexity at the minimum-height scale.
The denominator-295 control is outside this coding family (its smallest unit
shift mismatch count is eight). A $3x+q$ integer orbit obtained by clearing the
rational denominator is not a $3x+1$ integer cycle unless $q=1$.

No finite computation is a proof premise. Paper 173 and FLINT1's audited
qualitative consumer remain separate source-level imports; neither enters any
of RDN-R1–R4. This file neither certifies the whole external paper nor changes
its fixed-parameter quantifiers or ineffective thresholds.

| Candidate | Exact reviewed source |
|---|---|
| RDN-R1 | QUARTZ4/01 Q1–Q8, Q12–Q14; GTRA1/01 §1 and §8.1 review |
| RDN-R2 | GTRA1/01 C1–C5; QUARTZ4/01 §7.1; generic finite DK import |
| RDN-R3 | GTRA1/01 §§7.1–7.3; QUARTZ4/01 §8.1–8.2 independent challenge; Armstrong §§7–10 architecture |
| RDN-R4 | GTRA1/01 C11/C6 and §7.5; QUARTZ4/01 §8.3–8.4; Lagarias Lemma 2.2(1) only for simplified rate |

[Lead source](https://github.com/aaronksolomon/Collatz_Project/blob/d05f3eaa31fe871a5de859842b07b51ef892c84c/docs/research/integer-admissibility/coordination/rounds/rd01/2026-11-20-rd01-GTRA1-01-work.md) · [Independent challenge](https://github.com/aaronksolomon/Collatz_Project/blob/d05f3eaa31fe871a5de859842b07b51ef892c84c/docs/research/integer-admissibility/coordination/rounds/rd01/2026-11-20-rd01-QUARTZ4-01-work.md) ·
[Separate qualitative import audit](https://github.com/aaronksolomon/Collatz_Project/blob/d05f3eaa31fe871a5de859842b07b51ef892c84c/docs/research/integer-admissibility/coordination/rounds/rd01/2026-11-20-rd01-FLINT1-01-work.md).

The source authors retain priority for the local transfer/assembly. Classical
DK/Ostrowski and linear forms in logarithms, and the Armstrong project's
repetition/phase mechanism, are explicitly attributed above. No claim that
this consequence was absent from all earlier literature is made.
