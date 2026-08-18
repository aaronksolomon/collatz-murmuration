# Endpoint Coverage And Synchronization Results

Date: 2026-08-17

Status: active standalone theorem layer for the positive coprime legal
endpoint image; no positive-cycle exclusion claimed

This file follows the
[`Research Results File Standard`](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Chronology and strategy remain in the
[`work ledger`](./endpoint-image-work.md) and
[`IA Direction 11`](../directions/ia-directions-11.md). The claim-level intake
record is the [`Direction 11 return audit`](./IA11-return-audit.md).

## Common Result Context

Assume

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad
D:=2^n-3^u>1.
\tag{EIS-C.1}
```

Let

```math
\mathcal L_{u,z}:=\operatorname{Legal}(a),\qquad
N_{u,z}:=|\mathcal L_{u,z}|=\frac1n\binom nu.
\tag{EIS-C.2}
```

Write

```math
\Gamma_{u,z}:=\langle u,z\rangle,\qquad
P_{u,z}:=\mathbb Z_{\ge0}\setminus\Gamma_{u,z},\qquad
\mathcal J_{u,z}:=J(P_{u,z}).
\tag{EIS-C.3}
```

The legal-profile/semimodule correspondence identifies
$\mathcal L_{u,z}$ with $\mathcal J_{u,z}$. Let $\alpha$ be the inverse
canonical Knight unit modulo $D$, so

```math
\alpha^u=\frac12,\qquad
\alpha^z=\frac23,\qquad
\alpha^n=\frac13
\quad\text{in }\mathbb Z/D\mathbb Z.
\tag{EIS-C.4}
```

For $I\in\mathcal J_{u,z}$ define the flat-core endpoint

```math
E_D(I):=1+(\alpha-1)\sum_{g\in I}\alpha^g
\quad\text{in }\mathbb Z/D\mathbb Z.
\tag{EIS-C.5}
```

For $M\mid D$, reduction gives $E_M(I)\in\mathbb Z/M\mathbb Z$. Define

```math
\begin{aligned}
N_{E_M}(r)
&:=\#\{I\in\mathcal J_{u,z}:E_M(I)=r\},\\
\operatorname{Col}_2(E_M)
&:=\sum_{r\bmod M}N_{E_M}(r)^2,\\
\operatorname{Hit}_{u,z}(M)
&:=N_{E_M}(0).
\end{aligned}
\tag{EIS-C.6}
```

The closure target is $E_D(I)=0$. Equations (EIS-C.5)--(EIS-C.6) name one
established endpoint presentation; they do not define an independent
obstruction.

## Imported Foundations

1. `CRF-R6`--`CRF-R6a` give the gap-word/legal-bridge bijection and the
   unique maximum-walk root of every coprime gap necklace.
2. `AOP-R7.2` proves that every length-$n$, weight-$u$ binary word is
   primitive when $\gcd(n,u)=1$.
3. `SDP-R18.5`--`SDP-R18.9` identify legal profiles with order ideals and
   give the flat-core endpoint (EIS-C.5).
4. `SDP-R18a` gives the exact descent-rank distribution, including existence
   of legal profiles in every rank $1\le\delta\le z$.
5. `SZA-R7` gives, at every rank-$\delta$ legal profile, a canonical legal
   Boolean cube of dimension $\delta-1$ whose endpoint increments are units
   modulo every divisor of $D$.
6. `TB-R1` gives the order-ideal specialization of the complete flat-core
   endpoint enumerator.

No external theorem is newly imported.

## EIS-R1. Canonical Necklace Section And Rotation Coverage

**Status: Proved in the common result context.**

Every length-$n$, weight-$u$ binary necklace is primitive and has exactly
one odd-rooted rotation whose zero-gap word is maximum-walk rooted. Hence

```math
\boxed{
\mathcal L_{u,z}
\longleftrightarrow
\{\text{length-$n$, weight-$u$ binary necklaces}\}}
\tag{EIS-R1.1}
```

is a canonical bijection.

Let $w^{(j)}$ be the rotation of a rooted word $w$ after a prefix of length
$j$ containing $k_j$ one-bits. Then

```math
\boxed{
\rho(w^{(j)})
\equiv3^{k_j}2^{-j}\rho(w)\pmod D.}
\tag{EIS-R1.2}
```

If $\gamma$ is the canonical Knight unit, the multiplier is

```math
3^{k_j}2^{-j}=\gamma^{nk_j-uj}
\quad\text{in }(\mathbb Z/D\mathbb Z)^\times.
\tag{EIS-R1.3}
```

Consequently,

```math
\boxed{
\gcd(D,\rho(w^{(j)}))=\gcd(D,\rho(w)).}
\tag{EIS-R1.4}
```

For every divisor $c\mid D$,

```math
\boxed{
\#\{\text{rooted weight-$u$ words }w:\gcd(D,\rho(w))=c\}
=
n\#\{L\in\mathcal L_{u,z}:\gcd(D,\rho(L))=c\}.}
\tag{EIS-R1.5}
```

In particular, the rooted zero count is $n$ times the legal-root zero count.

**Proof.** Since $\gcd(n,u)=\gcd(u+z,u)=1$, a proper repetition number of a
weight-$u$ word would divide both $n$ and $u$, and is therefore one.
Zero-gap encoding identifies binary necklaces with cyclic length-$u$
nonnegative gap words of total weight $z$. `CRF-R6a` gives exactly one
maximum-walk root in every such gap necklace, and `CRF-R6` identifies that
root with one legal profile. This proves (EIS-R1.1).

Write $w=UV$, where $U$ has length $j$ and weight $k_j$. The affine
concatenation law gives

```math
\rho(UV)=3^{u-k_j}\rho(U)+2^j\rho(V),
```

```math
\rho(VU)=3^{k_j}\rho(V)+2^{n-j}\rho(U).
```

Multiplying the first identity by $3^{k_j}$ and using
$3^u\equiv2^n\pmod D$ proves (EIS-R1.2). The Knight-unit power equations
$\gamma^u=2$ and $\gamma^n=3$ prove (EIS-R1.3). Its multiplier is a unit,
which proves (EIS-R1.4). Every necklace has $n$ distinct rooted rotations and
one legal representative, proving (EIS-R1.5). $\square$

## EIS-R2. Interval-Component Autocorrelation Decomposition

**Status: Proved for every finite poset; the endpoint specialization uses the
common result context.**

For $K\subseteq U$ in $\mathcal J_{u,z}$, let

```math
\mathcal C(K,U)
:=
\pi_0\!\left(
\operatorname{Hasse}_{\mathrm{und}}(U\setminus K)
\right)
\tag{EIS-R2.1}
```

be the connected components of the induced undirected Hasse graph. For a
component $C$, put $\mathbf T^C:=\prod_{g\in C}T_g$, and define

```math
\mathscr H_{P_{u,z}}(\mathbf T)
:=
\sum_{I\in\mathcal J_{u,z}}\prod_{g\in I}T_g.
```

Then

```math
\boxed{
\mathscr H_{P_{u,z}}(\mathbf T)
\mathscr H_{P_{u,z}}(\mathbf T^{-1})
=
\sum_{\substack{K,U\in\mathcal J_{u,z}\\K\subseteq U}}
\prod_{C\in\mathcal C(K,U)}
\left(\mathbf T^C+\mathbf T^{-C}\right).}
\tag{EIS-R2.2}
```

In particular,

```math
\boxed{
|\mathcal J_{u,z}|^2
=
\sum_{\substack{K,U\in\mathcal J_{u,z}\\K\subseteq U}}
2^{|\mathcal C(K,U)|}.}
\tag{EIS-R2.3}
```

For $M\mid D$, define

```math
\omega_M(g):=(\alpha-1)\alpha^g
\quad\text{in }\mathbb Z/M\mathbb Z,
\qquad
\omega_M(C):=\sum_{g\in C}\omega_M(g).
\tag{EIS-R2.4}
```

In the group algebra of $\mathbb Z/M\mathbb Z$,

```math
\boxed{
\sum_{I,J\in\mathcal J_{u,z}}
\mathbf Z^{E_M(I)-E_M(J)}
=
\sum_{\substack{K,U\in\mathcal J_{u,z}\\K\subseteq U}}
\prod_{C\in\mathcal C(K,U)}
\left(
\mathbf Z^{\omega_M(C)}
+\mathbf Z^{-\omega_M(C)}
\right).}
\tag{EIS-R2.5}
```

Thus the exact second collision moment is

```math
\boxed{
\operatorname{Col}_2(E_M)
=
\sum_{\substack{K,U\in\mathcal J_{u,z}\\K\subseteq U}}
[\mathbf Z^0]
\prod_{C\in\mathcal C(K,U)}
\left(
\mathbf Z^{\omega_M(C)}
+\mathbf Z^{-\omega_M(C)}
\right).}
\tag{EIS-R2.6}
```

Apart from the diagonal case $K=U$, a connected $U\setminus K$ gives the
two nested ordered pairs $(U,K)$ and $(K,U)$; they collide exactly when
$\omega_M(U\setminus K)=0$. A disconnected interval gives precisely the
signed component relations

```math
\boxed{
\sum_{C\in\mathcal C(K,U)}
\varepsilon_C\omega_M(C)=0,
\qquad
\varepsilon_C\in\{-1,+1\}.}
\tag{EIS-R2.7}
```

**Proof.** For an ordered pair $(I,J)$ put $K:=I\cap J$ and $U:=I\cup J$.
No element of $I\setminus J$ is comparable with an element of
$J\setminus I$: either comparison and ideal closure would put the lower
element in both ideals. Hence every connected component of $U\setminus K$
lies wholly on one side.

Conversely, assign each component of $U\setminus K$ to one of two sides and
adjoin it to $K$. If $x$ belongs to an assigned component and $y\le x$, then
$y\in U$; if $y\notin K$, a saturated chain from $y$ to $x$ cannot meet $K$
and keeps $y$ in the same component. Each side is therefore an ideal. This
is a bijection between ordered pairs with meet $K$, join $U$, and sign
assignments to the components. Recording multivariate membership proves
(EIS-R2.2); setting every $T_g=1$ proves (EIS-R2.3). The specialization
$T_g=\mathbf Z^{\omega_M(g)}$ proves (EIS-R2.5), and coefficient extraction
proves (EIS-R2.6). The connected/disconnected alternatives give
(EIS-R2.7). $\square$

**Discussion.** The disconnected collision geometry is now reduced without
overlap to signed zero-sums of connected skew components. Minimal such
relations are the natural collision circuits; no theorem here classifies or
bounds their spectrum.

## EIS-R3. Translation-Blindness Of Unanchored Fiber Data

**Status: Proved for every map from a finite set to a finite cyclic group.**

Let $f:A\to\mathbb Z/M\mathbb Z$, put

```math
N_f(r):=\#\{a\in A:f(a)=r\},\qquad
\mu_f(r):=\frac{N_f(r)}{|A|},\qquad
\operatorname{Col}_q(f):=\sum_{r\bmod M}N_f(r)^q,
```

let $H(\mu_f)$ be its Shannon entropy, and set $f_c(a):=f(a)+c$. Then

```math
\boxed{
\sum_{a,b\in A}\mathbf Z^{f_c(a)-f_c(b)}
=
\sum_{a,b\in A}\mathbf Z^{f(a)-f(b)}.}
\tag{EIS-R3.1}
```

Consequently translation preserves

```math
\boxed{
\left(\operatorname{Col}_q(f)\right)_{q\ge2},
\quad
\left(|\widehat\mu_f(k)|\right)_{k\bmod M},
\quad
|\operatorname{supp}\mu_f|,
\quad
H(\mu_f),
\quad
\{N_f(r):r\bmod M\}_{\mathrm{multi}}.}
\tag{EIS-R3.2}
```

Even the complete sequence of collision moments determines only the multiset
of fiber sizes, not which fiber is labeled zero.

**Proof.** The added constant cancels from every difference, proving
(EIS-R3.1). Translation permutes the fiber labels and multiplies the $k$th
Fourier coefficient by a unit complex phase, proving (EIS-R3.2). The power
sums of the $M$ nonnegative integer fiber sizes determine their multiset, but
are unchanged by every permutation of the labels. $\square$

**Scope note.** An anchored statistic involving the actual zero label may
still be target-sensitive. This result excludes only a zero-specific
conclusion from unanchored fiber data alone.

## EIS-R4. Canonical-Cube Small-Divisor Saturation

**Status: Proved in the common result context for every divisor $M>1$ of
$D$.**

### EIS-R4a. Unit Subset-Sum Growth

**Status: Proved for every integer $M>1$.**

**Bound Result.** If $a_1,\ldots,a_m\in(\mathbb Z/M\mathbb Z)^\times$ and

```math
S_m
=
b+
\left\{
\sum_{j=1}^m\sigma_ja_j:
\sigma_j\in\{0,1\}
\right\},
```

then

```math
\boxed{|S_m|\ge\min(M,m+1).}
\tag{EIS-R4a.1}
```

**Proof.** Put $S_j=S_{j-1}\cup(S_{j-1}+a_j)$. If $S_{j-1}$ is not the
whole cyclic group and its size does not increase, then
$S_{j-1}+a_j=S_{j-1}$. Since the additive order of the unit $a_j$ is $M$,
this invariance forces $S_{j-1}$ to be the whole group, a contradiction.
The size therefore grows at every step until it reaches $M$. $\square$

### EIS-R4b. Cube Image And Multiplicity

**Status: Proved in the EIS-R4 domain.**

**Bound Result.** For a legal profile $L$ of descent rank $\delta(L)$, let
$C(L)$ be its `SZA-R7` canonical cube. Then

```math
\boxed{
|E_M(C(L))|
\ge\min(M,\delta(L)).}
\tag{EIS-R4b.1}
```

Hence

```math
\boxed{
\delta(L)\ge M
\Longrightarrow
E_M(C(L))=\mathbb Z/M\mathbb Z.}
\tag{EIS-R4b.2}
```

Put

```math
t:=\left\lfloor\frac{\delta(L)-1}{M-1}\right\rfloor.
```

If $t\ge1$, then for every $r\bmod M$,

```math
\boxed{
\#\{V\in C(L):E_M(V)=r\}
\ge M^{t-1}.}
\tag{EIS-R4b.3}
```

**Proof.** `SZA-R7` gives $\delta(L)-1$ Boolean directions. Under the
order-ideal correspondence, each direction adds one legal cell $g$, so its
flat-core increment is $(\alpha-1)\alpha^g$. Both $\alpha$ and
$\alpha-1$ are units modulo every $M\mid D$: if a prime $p\mid D$ divided
$\alpha-1$, then $\alpha\equiv1\pmod p$ and
$2\alpha^u\equiv1$ would give $2\equiv1\pmod p$. Apply EIS-R4a to prove
(EIS-R4b.1)--(EIS-R4b.2).

Partition $t(M-1)$ directions into $t$ blocks of size $M-1$. EIS-R4a makes
each block surjective. Choose arbitrary target residues on the first $t-1$
blocks and the required target residue on the last block; choose one subset
representation in every block and fix unused directions at zero. The
$M^{t-1}$ choices give distinct cube vertices, proving (EIS-R4b.3).
$\square$

### EIS-R4c. Linear-Modulus Saturation And First Miss

**Status: Proved in the EIS-R4 domain.**

**Bound Result.** For every divisor in the linear range,

```math
\boxed{
M\mid D,\qquad1<M\le z
\Longrightarrow
E_M(\mathcal L_{u,z})=\mathbb Z/M\mathbb Z.}
\tag{EIS-R4c.1}
```

Moreover,

```math
\boxed{
\operatorname{Hit}_{u,z}(M)
\ge
M^{\left\lfloor\frac{z-1}{M-1}\right\rfloor-1}.}
\tag{EIS-R4c.2}
```

If $\operatorname{Hit}_{u,z}(D)=0$, define

```math
m_{\mathrm{miss}}(u,z)
:=
\min\{
M>1:M\mid D,\ \operatorname{Hit}_{u,z}(M)=0
\}.
```

Then

```math
\boxed{m_{\mathrm{miss}}(u,z)>z.}
\tag{EIS-R4c.3}
```

**Proof.** `SDP-R18a` gives a legal profile of rank $z$. Apply EIS-R4b with
$\delta=z$. Equation (EIS-R4b.2) proves (EIS-R4c.1), and (EIS-R4b.3) with
target zero proves (EIS-R4c.2). If the full zero is absent, $M=D$ belongs to
the defining set of $m_{\mathrm{miss}}$; EIS-R4c.1 excludes every member of
that set at most $z$, proving (EIS-R4c.3). $\square$

**Scope note.** The theorem is conditional on divisibility $M\mid D$; it
does not assert that every row has a large collection of small determinant
divisors.

## EIS-R5. Weighted Skeleton Of The CRT Coverage Complex

**Status: Proved in the common result context.**

**Bound Result.** Write the prime-power factorization

```math
D=\prod_{i=1}^rq_i,\qquad q_i=p_i^{e_i},
```

and define

```math
\operatorname{CovCx}_{u,z}
:=
\left\{
S\subseteq\{1,\ldots,r\}:
\operatorname{Hit}_{u,z}\!\left(\prod_{i\in S}q_i\right)>0
\right\}.
\tag{EIS-R5.1}
```

Then $\operatorname{CovCx}_{u,z}$ is a downward-closed simplicial complex,
and

```math
\boxed{
\prod_{i\in S}q_i\le z
\Longrightarrow
S\in\operatorname{CovCx}_{u,z}.}
\tag{EIS-R5.2}
```

The complete vertex set lies in $\operatorname{CovCx}_{u,z}$ exactly when a
legal full-$D$ endpoint zero exists.

**Proof.** A witness divisible by a product of prime powers is divisible by
every subproduct, proving downward closure. Equation (EIS-R4c.1) applied to
$M=\prod_{i\in S}q_i$ proves (EIS-R5.2). The full product is $D$, so its
membership is exactly $\operatorname{Hit}_{u,z}(D)>0$. $\square$

**Discussion.** The complex distinguishes a marginal deficit, where one
prime-power vertex is absent, from a correlation deficit, where all vertices
may be present but their complete face is absent. EIS-R5 proves the weighted
linear skeleton only; it does not establish either type of deficit.

## Exact Open Boundary

The results above do not prove zero avoidance. They leave open:

1. classification or row-uniform bounds for minimal signed connected-skew
   collision circuits;
2. the first nonfaces of $\operatorname{CovCx}_{u,z}$ above modulus $z$;
3. any anchored theorem that distinguishes the full-$D$ zero fiber from the
   other endpoint fibers; and
4. synchronization or incompatibility of every prime-power obligation in one
   row-scale legal profile.

## Source Map

- [Constrained Rho Families](../constrained-rho-families/constrained-rho-families-results.md)
- [Signed Descent Polygon](../signed-descent-polygon/signed-descent-polygon-results.md)
- [Sparse Zero-Avoidance](../sparse-zero-avoidance/sparse-zero-avoidance-results.md)
- [Tractability Boundary](../tractability-boundary/tractability-boundary-results.md)
- [Actual-Orbit Packing](../actual-orbit-packing/actual-orbit-packing-results.md)
