# Endpoint Coverage And Synchronization Results

Date: 2026-08-19

Status: active standalone theorem layer for the positive coprime legal
endpoint image; no positive-cycle exclusion claimed

This file follows the
[`Research Results File Standard`](../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Chronology and strategy remain in the
[`work ledger`](./endpoint-image-work.md) and
[`IA Direction 12`](../directions/ia-directions-12.md). The claim-level intake
records are the [`Direction 11 return audit`](./IA11-return-audit.md) and the
[`mass/target return audit`](./EIS-mass-return-audit.md), followed by the
[`Direction-12 return audit`](./EIS-D12-return-audit.md).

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
7. `SDP-R18e`--`SDP-R18g` and `OAC-R1` give the Frobenius-coordinate
   positive mass $S_+$ and the exact identity
   $\rho_{\mathrm{mech}}-\rho=4S_+$.
8. `TB-R4` gives the nonlegal interval kernels against which the anchored
   legal polynomial is compared.
9. `XRS-R18` gives the fixed positive Bezout-ray rational representative.
10. `SZA-R1`, `SZA-R7`, and `SZA-R13` give the near-critical legal-language
    entropy and complete canonical-cube overlap exponents.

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

**Compute Support.** The direct exact audit in
[`2026-08-17-IA11-sync-compute.md`](./compute-returns/2026-08-17-IA11-sync-compute.md)
verified (EIS-R2.3) on all $7{,}208{,}345$ ordered pairs from the thirteen
rows with $u+z\le18$ and verified the signed component relation on every flat
collision among $216{,}245$ profiles through $u+z\le23$. The prior `SSR-E1`
endpoint coordinate differs on its finite panel by a row unit and the
profile factor $2^{H(L)-1}$; its $51$ raw collision pairs are therefore not
flat-$E_D$ collisions. Raw records are indexed by
`working_data/endpoint-image-tractability/IA11-sync-summary.md`.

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

## EIS-R6. Positive-Mass Endpoint Coordinate And Injective Lift

**Status: Proved in the common result context.**

For a gap $g=\Phi(a,b)$, retain the normalized positive mass

```math
s_+(g):=\frac{2^{u+a-b}3^b}{24},
\qquad
S_+(A):=\sum_{g\in A}s_+(g).
\tag{EIS-R6.1}
```

For every divisor $M>1$ of $D$, put

```math
\kappa_M:=24(\alpha-1)2^{-n}\pmod M,
\qquad
\operatorname{Tgt}_{S_+}(M):=-\kappa_M^{-1}\pmod M.
\tag{EIS-R6.2}
```

Both quantities are well defined and $\kappa_M$ is a unit. Every legal ideal
$I$ satisfies

```math
\boxed{
E_M(I)=1+\kappa_MS_+(I)\pmod M,}
\tag{EIS-R6.3}
```

and therefore

```math
\boxed{
\begin{aligned}
E_M(I)=0
&\iff S_+(I)\equiv\operatorname{Tgt}_{S_+}(M)\pmod M,\\
E_M(I)=E_M(J)
&\iff S_+(I)\equiv S_+(J)\pmod M.
\end{aligned}}
\tag{EIS-R6.4}
```

For $M=D$, choosing arbitrary integer lifts
$\widetilde E_D(I),\widetilde E_D(J)$, one also has

```math
\boxed{
\gcd\!\left(D,\widetilde E_D(I)-\widetilde E_D(J)\right)
=
\gcd\!\left(D,S_+(I)-S_+(J)\right).}
\tag{EIS-R6.5}
```

For every finite cell set $A$ and every connected skew component $C$,

```math
\sum_{g\in A}\alpha^g
\equiv24\,2^{-n}S_+(A)\pmod M,
\qquad
\omega_M(C)=\kappa_MS_+(C).
\tag{EIS-R6.6}
```

Hence an EIS-R2 signed component circuit is exactly an integer equation

```math
\boxed{
\sum_C\varepsilon_CS_+(C)=mM,
\qquad \varepsilon_C\in\{-1,+1\},\quad m\in\mathbb Z.}
\tag{EIS-R6.7}
```

The integer lift is injective on the fixed row. More precisely,

```math
\boxed{
\rho_{\mathrm{mech}}(n,u)-\rho(w(L))=4S_+(I(L)),}
\tag{EIS-R6.8}
```

and if the one-bit positions are
$j_t=t+\lfloor tz/u\rfloor-L_t$, then

```math
\rho(w(L))=\sum_{t=0}^{u-1}2^{j_t}3^{u-1-t}
\tag{EIS-R6.9}
```

recovers $j_0,j_1,\ldots,j_{u-1}$ successively by $2$-adic valuation after
subtracting the preceding summands. Thus

```math
\boxed{
I\ne J,\quad E_D(I)=E_D(J)
\Longrightarrow
S_+(I)-S_+(J)=mD
\text{ for a unique }m\in\mathbb Z\setminus\{0\}.}
\tag{EIS-R6.10}
```

**Proof.** Since $g=uz-au-bz$ and
$\alpha^u=2^{-1}$, $\alpha^z=2/3$,

```math
\alpha^g=2^{a-b-z}3^b=24\,2^{-n}s_+(g)\pmod M.
```

Summation and (EIS-C.5) prove (EIS-R6.3) and (EIS-R6.6). Every prime divisor
of $D$ is coprime to $24$; if it divided $\alpha-1$, then
$2\alpha^u=1$ would give $2=1$. Hence $\kappa_M$ is a unit, proving
(EIS-R6.4)--(EIS-R6.7). Equation (EIS-R6.8) is `OAC-R1.3`, equivalently
`SDP-R18g.3`, in normalized mass. The repeated-valuation decoding in
`SDP-R18g` proves injectivity, and congruence modulo $D$ then gives the
nonzero wrap in (EIS-R6.10). $\square$

**Discussion.** The mass coordinate is an exact integer serialization of the
legal word, not a compression of the legal language. Fixed-target exclusion
is equivalently avoidance of the single coset
$\operatorname{Tgt}_{S_+}(D)+D\mathbb Z$ by the injective legal mass set.

## EIS-R7. Universal Dyadic--Ternary Mass Refinement

**Status: Proved for every coprime positive Ferrers triangle and the displayed
cell domain.**

Write

```math
s_{a,b}:=\frac{2^{u+a-b}3^b}{24}.
```

If $(a,b)\in\mathcal T_{u,z}$, $a\ge2$, and $1\le k\le b-1$, then all cells
on the right below also lie in $\mathcal T_{u,z}$ and

```math
\boxed{
s_{a,b}
=s_{a,b-k}+\sum_{i=1}^ks_{a-1,b-i}.}
\tag{EIS-R7.1}
```

The right-hand support is connected in the undirected Hasse graph. Thus a
singleton cell and a larger connected staircase can have exactly the same
positive integer mass.

**Proof.** Positivity of the new coordinates follows from
$a\ge2$ and $k\le b-1$; decreasing either coordinate preserves the strict
triangle inequality. Division by $s_{a,b}$ gives

```math
\left(\frac23\right)^k
+\sum_{i=1}^k\frac{2^{i-1}}{3^i}
=1.
```

The cells $(a-1,b-i)$ form a chain and $(a,b-k)$ is adjacent to its final
cell. $\square$

**Scope note.** This is an exact cell-set refinement. It does not assert
that both sides occur as connected skew components in every legal interval,
or that these moves generate every equality of positive masses.

**Compute Support.** In the complete $n\le23$ endpoint census, the only two
off-diagonal flat collisions occur on $(u,z,D)=(13,8,502829)$. Their common
three-cell side has mass $124659$ and each large side has mass $627488$, so
the signed difference is exactly $D$. The two large sides differ by
$s_+(1)=69984=s_+(22)+s_+(30)+s_+(33)+s_+(38)+s_+(46)$, an instance of
(EIS-R7.1). Exact records are in
`working_data/endpoint-image-tractability/EIS-circuits-01-collisions.csv`.

## EIS-R8. Unit-Gauge Orbit Theorem

**Status: Proved for every map into $\mathbb Z/D\mathbb Z$.**

Let $\chi:A\to\mathbb Z/D\mathbb Z$ and let
$v:A\to(\mathbb Z/D\mathbb Z)^\times$. Define
$\chi_v(a):=v(a)\chi(a)$. Then

```math
\boxed{
\chi_v(a)=0\iff\chi(a)=0,
\qquad
\gcd(D,\chi_v(a))=\gcd(D,\chi(a)).}
\tag{EIS-R8.1}
```

The unit orbits of $\mathbb Z/D\mathbb Z$ are exactly

```math
\boxed{
\mathcal O_d:=\{r\bmod D:\gcd(D,r)=d\},
\qquad d\mid D,}
\tag{EIS-R8.2}
```

and

```math
\boxed{|\mathcal O_d|=\varphi(D/d).}
\tag{EIS-R8.3}
```

Consequently, profile-dependent unit gauges can independently relabel each
profile anywhere inside its fixed gcd orbit. The zero set and full coverage-
divisor data are intrinsic; ordinary nonzero collision fibers and collision
moments are not.

**Proof.** Units preserve zero and gcd, proving (EIS-R8.1). Write
$r=dr'$ with $r'$ a unit modulo $D/d$. Reduction of units modulo $D/d$ is
surjective prime-power by prime-power, so any two members of $\mathcal O_d$
are related by a unit modulo $D$. This proves transitivity and the orbit
count. Independent choice of $v(a)$ proves the relabeling statement.
$\square$

## EIS-R9. Target-Anchored Legal Polynomial And Ray Separation

**Status: Proved in the common result context; the real and integral ray
statements additionally assume the fixed positive Bezout-ray hypotheses of
`XRS-R18`.**

For a nonempty legal ideal $I$, put

```math
S_I(Y):=\sum_{g\in I}Y^g,
\qquad
A_I(Y):=Y^nS_I(Y)-\sum_{j=0}^{z-1}Y^j.
\tag{EIS-R9.1}
```

Then

```math
\boxed{E_D(I)=0\iff A_I(\alpha)=0\pmod D.}
\tag{EIS-R9.2}
```

The coefficients of $A_I$ are $-1$ on $[0,z-1]$, zero on $[z,n-1]$, and
$+1$ on $n+I$. Hence $A_I$ has exactly one coefficient sign change and one
positive real root.

Now assume fixed $a,b\in\mathbb Z_{>0}$ with
$au-bz=1$ and $\beta_3<a/b<1$. Put

```math
y:=\frac{3^b}{2^{a+b}},
\qquad
\Lambda:=\frac{2^n}{3^u}>1.
\tag{EIS-R9.3}
```

Then

```math
y^u=\frac1{2\Lambda^b},
\qquad
y^z=\frac2{3\Lambda^a},
\qquad
y^n=\frac1{3\Lambda^{a+b}},
\tag{EIS-R9.4}
```

and every finite legal ideal obeys the uniform real separation

```math
\boxed{
A_I(y)
\le\frac{y^n+y^z-1}{1-y}<0.}
\tag{EIS-R9.5}
```

Let $s:=2^{a+b}$, $q:=3^b$, and $r_I:=\deg A_I$. If $E_D(I)=0$, then

```math
\boxed{
\operatorname{AnchInt}_{a,b}(I)
:=-s^{r_I}A_I(q/s)
\in D\mathbb Z_{>0}.}
\tag{EIS-R9.6}
```

**Proof.** The unit argument in `EIS-R4b` gives
$1-\alpha\in(\mathbb Z/D\mathbb Z)^\times$. From $\alpha^n=1/3$ and
$\alpha^z=2/3$,

```math
\frac{\alpha^n}{1-\alpha}
=\frac{1-\alpha^z}{1-\alpha}
=\sum_{j=0}^{z-1}\alpha^j,
```

which is equivalent to (EIS-R9.2). The coefficient blocks are disjoint, and
Descartes' rule together with $A_I(0)<0$ and eventual positivity proves the
root statement. The Bezout identity gives (EIS-R9.4), hence
$y^z+y^n<1$. Since $0<y<1$ and $S_I(y)\le(1-y)^{-1}$,
(EIS-R9.5) follows. Finally $q/s\equiv\alpha\pmod D$ by `XRS-R18`; clearing
the unit denominator proves divisibility in (EIS-R9.6), while (EIS-R9.5)
proves strict positivity. $\square$

**Discussion.** This is a distinguished-target norm interface. The theorem
does not bound $\operatorname{AnchInt}_{a,b}(I)$ above by $D$ for row-scale
legal support.

## EIS-R10. Target-Specific Entropy-Loss Threshold

**Status: Proved along positive coprime near-critical row families with
$u/n\to\theta_*:=1/\log_2 3$ and $D=2^{n-o(n)}$.**

Put

```math
c_*:=1-H_2(\theta_*)=0.0500444728116696\ldots.
\tag{EIS-R10.1}
```

Then

```math
\frac{N_{u,z}}D=2^{-c_*n+o(n)}.
\tag{EIS-R10.2}
```

**Bound Result.** If a target-specific argument proves

```math
\operatorname{Hit}_{u,z}(D)
\le2^{\eta n+o(n)}\frac{N_{u,z}}D
\tag{EIS-R10.3}
```

with a constant $\eta<c_*$, then

```math
\boxed{\operatorname{Hit}_{u,z}(D)=0}
\tag{EIS-R10.4}
```

for all sufficiently large rows in the family.

The complete canonical-cube cover has mean-overlap exponent
$\kappa_{\mathrm{cube}}=0.2512270195\ldots$, so absolute aggregation through
that cover exceeds the admissible loss threshold by

```math
\boxed{
\kappa_{\mathrm{cube}}-c_*
=0.2011825467\ldots.}
\tag{EIS-R10.5}
```

Moreover its maximum dimension $z-1$ has exponent
$1-\theta_*=0.3690702464\ldots$, leaving an entropy gap

```math
\boxed{
H_2(\theta_*)-(1-\theta_*)
=0.5808852808\ldots}
\tag{EIS-R10.6}
```

relative to the full legal language.

**Proof.** Equation (EIS-R10.2) is `SZA-R1`. Substitution in
(EIS-R10.3) gives an upper bound
$2^{-(c_*-\eta)n+o(n)}\to0$; the hit count is a nonnegative integer, proving
(EIS-R10.4). Equations (EIS-R10.5)--(EIS-R10.6) are direct subtraction from
the `SZA-R13` mean-overlap exponent and the maximum cube dimension $z-1$.
$\square$

**Scope note.** The inequality $\eta<c_*$ is a sufficient threshold for the
displayed bound. Failure to meet it does not prove that another argument
cannot exclude zero.

## EIS-R11. Modular-Valuation Target-Fiber Identities

**Status: Proved for every finite distributive ideal lattice equipped with an
additive integer valuation; the endpoint and CRT specializations use the
common result context.**

For $M>1$ dividing $D$, put

```math
Z_M
:=
\{I\in\mathcal J_{u,z}:E_M(I)=0\}
=
\{I:S_+(I)\equiv\operatorname{Tgt}_{S_+}(M)\pmod M\}.
\tag{EIS-R11.1}
```

### EIS-R11a. Meet--Join And Lobe Identities

**Status: Proved in the EIS-R11 domain.**

For all finite cell sets $I,J$,

```math
\boxed{
S_+(I)+S_+(J)
=S_+(I\cap J)+S_+(I\cup J).}
\tag{EIS-R11a.1}
```

Consequently, if $I,J\in Z_M$, then

```math
\boxed{
S_+(I\cap J)-\operatorname{Tgt}_{S_+}(M)
\equiv
-\left(S_+(I\cup J)-\operatorname{Tgt}_{S_+}(M)\right)
\pmod M,}
\tag{EIS-R11a.2}
```

and hence

```math
\boxed{I\cap J\in Z_M\iff I\cup J\in Z_M.}
\tag{EIS-R11a.3}
```

Writing $A:=I\setminus J$ and $B:=J\setminus I$, one also has

```math
\boxed{S_+(A)\equiv S_+(B)\pmod M,}
\tag{EIS-R11a.4}
```

and

```math
\boxed{
I\cap J,\ I\cup J\in Z_M
\iff
S_+(A)\equiv S_+(B)\equiv0\pmod M.}
\tag{EIS-R11a.5}
```

**Proof.** Each cell in $I\cap J$ is counted twice on both sides of
(EIS-R11a.1), and each cell in the symmetric difference is counted once.
Reducing modulo $M$ with both left summands equal to the target proves
(EIS-R11a.2)--(EIS-R11a.3). Subtracting the common intersection mass from
the two target congruences proves (EIS-R11a.4); substituting the disjoint
decompositions $I=(I\cap J)\sqcup A$ and
$J=(I\cap J)\sqcup B$ proves (EIS-R11a.5). $\square$

### EIS-R11b. CRT Intersection Identity

**Status: Proved in the EIS-R11 domain.**

For pairwise coprime divisors $M_1,\ldots,M_k$ of $D$,

```math
\boxed{
Z_{\prod_{i=1}^kM_i}
=
\bigcap_{i=1}^kZ_{M_i}.}
\tag{EIS-R11b.1}
```

Thus a minimal nonface of $\operatorname{CovCx}_{u,z}$ is exactly a
divisibility-minimal product of full prime-power factors on which the hit
count vanishes.

**Proof.** By EIS-R6, membership in $Z_M$ is equivalent to the same integer
endpoint numerator being divisible by $M$. For pairwise coprime moduli,
simultaneous divisibility is equivalent to divisibility by their product.
$\square$

**Compute Support.** In the high-row sampled series, all $284{,}852$ target
pairs had simultaneous meet/join outcomes, as forced by (EIS-R11a.3). The
exact rates remain supporting evidence only. Artifacts are indexed by
`working_data/endpoint-image-tractability/EIS-hirow-summary.md`.

## EIS-R12. Primitive Shape Mass And Macroscopic Neutrality

**Status: Proved for finite nonempty Frobenius-cell configurations in the
common result context. Signed statements allow arbitrary integer
coefficients on the displayed finite support.**

Let $x=\Phi(a,b)$ denote a Frobenius cell. For a finite signed configuration

```math
\xi=\sum_{a,b}\xi_{a,b}[a,b],
\qquad \xi_{a,b}\in\mathbb Z,
\qquad \operatorname{supp}\xi\ne\varnothing,
```

put

```math
\begin{aligned}
\mu_{a-b}(\xi)
&:=\min_{\xi_{a,b}\ne0}(a-b),\\
\mu_b(\xi)
&:=\min_{\xi_{a,b}\ne0}b,\\
W_{+,\mathrm{prim}}(\xi)
&:=\sum_{a,b}\xi_{a,b}
2^{a-b-\mu_{a-b}(\xi)}3^{b-\mu_b(\xi)},\\
\operatorname{span}_{a-b}(\xi)
&:=\max_{\operatorname{supp}\xi}(a-b)
-\min_{\operatorname{supp}\xi}(a-b),\\
\operatorname{span}_b(\xi)
&:=\max_{\operatorname{supp}\xi}b
-\min_{\operatorname{supp}\xi}b.
\end{aligned}
\tag{EIS-R12.1}
```

### EIS-R12a. Shape-Determined Normalized Increments

**Status: Proved in the EIS-R12 domain.**

For ordered cells $x_i=\Phi(a_i,b_i)$ and every $M\mid D$,

```math
\boxed{
\omega_M(x_i)\omega_M(x_1)^{-1}
=
2^{a_i-a_1}
\left(\frac32\right)^{b_i-b_1}
\pmod M.}
\tag{EIS-R12a.1}
```

Hence $M$ and the ordered translated Frobenius shape determine the complete
normalized endpoint-increment signature.

**Proof.** The rowwise factor $\alpha-1$ cancels. Equation (EIS-R6.6) gives
$\alpha^{\Phi(a,b)}$ as a rowwise unit times $2^{a-b}3^b$ modulo $M$.
Taking the ratio proves (EIS-R12a.1). $\square$

### EIS-R12b. Primitive-Mass Factorization And Transport

**Status: Proved in the EIS-R12 domain.**

Extending $S_+$ linearly to signed configurations gives

```math
\boxed{
S_+(\xi)
=
2^{u-3+\mu_{a-b}(\xi)}
3^{\mu_b(\xi)-1}
W_{+,\mathrm{prim}}(\xi).}
\tag{EIS-R12b.1}
```

The prefactor is an integer coprime to every $M\mid D$. Therefore

```math
\boxed{
M\mid S_+(\xi)
\iff
M\mid W_{+,\mathrm{prim}}(\xi).}
\tag{EIS-R12b.2}
```

For a $0/1$ cell set, $W_{+,\mathrm{prim}}$ is a positive integer invariant
under simultaneous translation of all Frobenius coordinates. Thus a
translated shape neutral modulo $M$ on one fitting row is neutral on every
fitting row for which $M\mid D$.

**Proof.** Factor the minimum dyadic and ternary powers from the definition
of $S_+$. Gap positivity implies the displayed dyadic exponent is
nonnegative. Since every divisor of $D$ is coprime to $6$, the prefactor is a
unit modulo $M$, proving the equivalence. Coordinate translation shifts the
two minima by exactly the shifts in the coordinates, leaving every exponent
inside $W_{+,\mathrm{prim}}$ unchanged. $\square$

### EIS-R12c. Signed Shape-Capacity Bound

**Status: Proved in the EIS-R12 domain.**

If $W_{+,\mathrm{prim}}(\xi)\ne0$ and $M\mid S_+(\xi)$, then

```math
\boxed{
\log_2M
\le
\log_2\|\xi\|_1
+\operatorname{span}_{a-b}(\xi)
+(\log_2 3)\operatorname{span}_b(\xi).}
\tag{EIS-R12c.1}
```

**Bound Result.** In particular, if a sequence of non-alias configurations
$\xi_j$ satisfies

```math
\log\|\xi_j\|_1
+\operatorname{span}_{a-b}(\xi_j)
+\operatorname{span}_b(\xi_j)
=o(\log D_j),
\tag{EIS-R12c.2}
```

then $D_j\nmid S_+(\xi_j)$ for all sufficiently large $j$.

**Proof.** A nonzero multiple of $M$ has absolute value at least $M$, while

```math
|W_{+,\mathrm{prim}}(\xi)|
\le
\|\xi\|_1
2^{\operatorname{span}_{a-b}(\xi)}
3^{\operatorname{span}_b(\xi)}.
```

Combine this with (EIS-R12b.2) and take binary logarithms. The little-$o$
condition makes the right side smaller than $\log_2D_j$ eventually.
$\square$

### EIS-R12d. Connected Neutral-Support Lower Bound

**Status: Proved for nonempty connected $0/1$ cell sets in the EIS-R12
domain, with connectivity in the undirected Frobenius Hasse graph.**

**Bound Result.** If $\mathcal B$ is connected, $s:=|\mathcal B|$, and
$M\mid S_+(\mathcal B)$, then

```math
\boxed{
\log_2M
\le
\log_2s+(1+\log_2 3)(s-1).}
\tag{EIS-R12d.1}
```

Consequently, as $M\to\infty$,

```math
\boxed{
s
\ge
\frac{\log_2M}{1+\log_2 3}
-O(\log\log M).}
\tag{EIS-R12d.2}
```

**Proof.** A connected $s$-cell grid support has
$\Delta a+\Delta b\le s-1$. Hence

```math
\operatorname{span}_{a-b}(\mathcal B)
\le\Delta a+\Delta b,
\qquad
\operatorname{span}_b(\mathcal B)=\Delta b.
```

The positive primitive mass is nonzero, so EIS-R12c with
$\|\mathcal B\|_1=s$ gives (EIS-R12d.1). Rearrangement, using
$\log_2s=O(\log\log M)$ at the implicit lower-bound scale, gives
(EIS-R12d.2). $\square$

**Compute Support.** The repeated translated shape
$((0,9),(6,0))$ has primitive mass
$3^9+2^{15}=52451=7\cdot7493$, explaining its exact cross-row neutrality
modulo $7$. The equality of translated-shape and combined-signature counts
in the witness audit is forced by EIS-R12a and is not a separate empirical
result.

## EIS-R13. Canonical-Cube Target Shattering

**Status: Proved in the common result context for every divisor
$1<M\le z$ of $D$, using a rank-$z$ canonical legal Boolean cube.**

Let $C$ be a rank-$z$ canonical cube, with $z-1$ unit endpoint directions.
Put

```math
r_M:=\left\lfloor\frac{z-M}{M}\right\rfloor.
\tag{EIS-R13.1}
```

### EIS-R13a. Target Boolean Sublattices

**Status: Proved in the EIS-R13 domain.**

**Bound Result.** The target fiber $Z_M$ contains a Boolean sublattice of
dimension at least

```math
\boxed{r_M.}
\tag{EIS-R13a.1}
```

**Proof.** Reserve $M-1$ cube directions. EIS-R4a makes their subset-sum
image all of $\mathbb Z/M\mathbb Z$, so choose a subset placing the cube
base at the target. Partition the remaining directions into $r_M$ blocks of
size $M$. In each block, the $M+1$ partial sums
$0,a_1,a_1+a_2,\ldots,a_1+\cdots+a_M$ cannot all be distinct modulo $M$;
their difference gives a nonempty zero-sum subset. Toggling these
pairwise disjoint zero-sum subsets independently gives the claimed Boolean
sublattice inside $Z_M$. $\square$

### EIS-R13b. Forced Convexity And Meet--Join Behavior

**Status: Proved in the EIS-R13 domain.**

**Bound Result.**

If $z\ge2M$, then

```math
\boxed{Z_M\text{ is neither order-convex nor chain-convex}.}
\tag{EIS-R13b.1}
```

If $z\ge3M$, then $Z_M$ contains a Boolean square, hence target pairs whose
meet and join both remain in $Z_M$. If $z\ge3M-2$, there also exist
$I,J\in Z_M$ such that

```math
\boxed{I\cap J\notin Z_M,\qquad I\cup J\notin Z_M.}
\tag{EIS-R13b.2}
```

**Proof.** When $z\ge2M$, EIS-R13a supplies two comparable target vertices
whose difference is a nonempty zero-sum set of at least two unit directions.
Every saturated chain between them has a first one-cell step, which leaves
the target, proving (EIS-R13b.1). When $z\ge3M$, two independent zero-sum
blocks give the Boolean square.

For the failure pair, $z-1\ge3(M-1)$. Partition that many directions into
three blocks $A,B,C$ of size $M-1$. Choose a nonzero residue $r$ and subsets
of $A$ and $B$ each summing to $r$. Choose a subset of $C$ placing the common
base at target residue minus $r$. The two vertices obtained by toggling the
chosen $A$- and $B$-subsets are target vertices. Their meet has residue
target minus $r$, and their join has residue target plus $r$, so both miss.
$\square$

**Discussion.** For fixed $M$ and large $z$, the target fiber simultaneously
contains large meet/join-closed Boolean sublattices and explicit meet/join
failure pairs. Convexity and lattice closure therefore do not characterize
the local target fiber.

## EIS-R14. Fixed-Modulus Rooted Affine Equidistribution

**Status: Proved for every fixed $M>1$ coprime to $6$ and every fixed
$\theta_0\in(0,1/2)$; the legal-root consequence additionally assumes the
common result context and $M\mid D$.**

For $r\in\mathbb Z/M\mathbb Z$, define

```math
N_{\rho,M}^{\mathrm{root}}(r)
:=
\#\{w\in\{0,1\}^n:|w|_1=u,\ \rho(w)\equiv r\pmod M\}.
\tag{EIS-R14.1}
```

Let $\mathsf T_0^{(M)},\mathsf T_1^{(M)}$ be the permutation matrices on
$\mathbb Z/M\mathbb Z$ of

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
\tag{EIS-R14.2}
```

with rows indexing sources and columns indexing images.

### EIS-R14a. Exact Affine Return Formula

**Status: Proved in the EIS-R14 domain.**

**Bound Result.**

For every residue $r$,

```math
\boxed{
N_{\rho,M}^{\mathrm{root}}(r)
=
[y^u]
\left(\mathsf T_0^{(M)}+y\mathsf T_1^{(M)}\right)^n_{0,\,2^{-n}r}.}
\tag{EIS-R14a.1}
```

The directed graph generated by the two branch permutations is strongly
connected and primitive.

**Proof.** Expanding the matrix power records every length-$n$ branch word,
with $y$ marking its one-count. Starting from zero, the endpoint is
$T_w(0)=2^{-n}\rho(w)$, proving (EIS-R14a.1).

In the affine permutation group,

```math
T_0T_1T_0^{-1}T_1^{-1}(x)=x-\frac14.
```

Translation by the unit $-1/4$ generates the additive group modulo $M$.
Because inverses of finite permutations are positive powers, the directed
semigroup reaches every residue from every other residue. The loop
$T_0(0)=0$ makes the strongly connected graph primitive. $\square$

### EIS-R14b. Fixed-Modulus Mixing

**Status: Proved in the EIS-R14 domain.**

**Bound Result.** There are constants $c_{M,\theta_0}>0$ and
$C_{M,\theta_0}<\infty$ such that, uniformly for
$\theta_0\le u/n\le1-\theta_0$ and all $r\bmod M$,

```math
\boxed{
N_{\rho,M}^{\mathrm{root}}(r)
=
\frac1M\binom nu
+O_{M,\theta_0}\!\left(
\binom nu e^{-c_{M,\theta_0}n}
\right).}
\tag{EIS-R14b.1}
```

**Proof.** Let $\Pi$ be projection onto the constant vectors and put
$\mathsf A(y):=\mathsf T_0^{(M)}+y\mathsf T_1^{(M)}$. Since both branch
matrices are permutations, they commute with $\Pi$ and

```math
\mathsf A(y)^n\Pi=(1+y)^n\Pi.
```

This contributes $M^{-1}(1+y)^n$ to every matrix entry.

For coefficient extraction set $s=u/(n-u)$ and write $y=se^{it}$. The
nonnegative matrix $\mathsf A(s)$ is primitive by EIS-R14a, with Perron root
$1+s$ and a strict spectral gap on $\ker\Pi$. For $t\ne0$, the two labeled
edges out of $x=-1/2$ have the same image, so the corresponding entry has
weight $1+se^{it}$ and modulus strictly below $1+s$. The equality case in
the Perron comparison therefore gives

```math
\rho\!\left(\mathsf A(se^{it})\right)<1+s
\qquad(t\ne0).
```

At $t=0$ the same strict inequality holds on $\ker\Pi$. The saddle radii
$s$ lie in a compact positive interval when
$u/n\in[\theta_0,1-\theta_0]$. Compactness in $(s,t)$ supplies a uniform
spectral gap, and finite-dimensional resolvent bounds give constants
$C<\infty$ and $\delta>0$ with

```math
\left\|\mathsf A(se^{it})^n(I-\Pi)\right\|
\le C\bigl((1+s)(1-\delta)\bigr)^n.
```

Cauchy coefficient extraction on $|y|=s$ bounds the error by
$Cs^{-u}(1+s)^n(1-\delta)^n$. Uniform Stirling estimates on the same compact
density interval give
$\binom nu\asymp s^{-u}(1+s)^n/\sqrt n$. Absorbing the polynomial factor
into a smaller exponential proves (EIS-R14b.1). $\square$

### EIS-R14c. Legal Fixed-Modulus Density And Zero Integrality

**Status: The density estimate is proved in the common result context for
fixed $M\mid D$; the zero-integrality identity and its pointwise exclusion
criteria are exact for every $M\mid D$, including $M=D$.**

**Bound Result.** Uniformly on the density range of EIS-R14b,

```math
\boxed{
\operatorname{Hit}_{u,z}(M)
=
\frac{N_{u,z}}M
+O_{M,\theta_0}\!\left(
N_{u,z}e^{-c_{M,\theta_0}n}
\right).}
\tag{EIS-R14c.1}
```

Moreover,

```math
\boxed{
N_{\rho,M}^{\mathrm{root}}(0)
=n\operatorname{Hit}_{u,z}(M)
\in n\mathbb Z_{\ge0}.}
\tag{EIS-R14c.2}
```

Thus either of the pointwise estimates

```math
N_{\rho,D}^{\mathrm{root}}(0)<n,
\qquad\text{or}\qquad
\max_{r\bmod D}N_{\rho,D}^{\mathrm{root}}(r)<n,
\tag{EIS-R14c.3}
```

forces $\operatorname{Hit}_{u,z}(D)=0$.

**Proof.** EIS-R1 gives one legal representative and $n$ distinct rotations
per primitive necklace, while zero of $\rho$ modulo $M$ is rotation
invariant. Divide EIS-R14b at $r=0$ by $n$ and use
$N_{u,z}=\binom nu/n$ to prove (EIS-R14c.1)--(EIS-R14c.2). A nonnegative
multiple of $n$ smaller than $n$ is zero, proving (EIS-R14c.3). $\square$

**Scope note.** The constants depend on fixed $M$. No uniform estimate is
proved when $M=M(n)$ grows, and this theorem supplies no full-$D$ mixing
bound.

## EIS-R15. Ambient Principal-Rectangle Mass And Prefix Restriction

**Status: Proved for ambient Frobenius principal rectangles in the common
result context. The decoded-prefix conclusion additionally assumes the
rectangle is the removed filter between a supplied comparable pair of
decoded full-zero rungs.**

**Bound Result.**

For a gap $x=\Phi(a,b)$, define its ambient principal upper rectangle

```math
F_{a,b}^{\mathrm{amb}}
:=
\{\Phi(c,d):1\le c\le a,\ 1\le d\le b\}.
\tag{EIS-R15.1}
```

If $F_{a,b}^{\mathrm{amb}}$ is contained in a legal ideal $I$, then it equals
the principal upper filter $U_I(x)$. Its normalized positive mass is

```math
\boxed{
S_+\!\left(F_{a,b}^{\mathrm{amb}}\right)
=
2^{u-b-2}(2^a-1)(3^b-2^b).}
\tag{EIS-R15.2}
```

If this mass equals $mD$ for $m\in\mathbb Z_{>0}$, then

```math
\boxed{\nu_2(m)=u-b-2.}
\tag{EIS-R15.3}
```

If, in addition, this rectangle is the removed filter between comparable
decoded rungs $I(L_j)$ and $I(L_{j-m})$, then

```math
\boxed{
\operatorname{lcp}(w_j,w_{j-m})=u-b.}
\tag{EIS-R15.4}
```

**Proof.** Reverse product order makes the ambient upper cone from
$\Phi(a,b)$ the displayed rectangle. Summing $s_+(\Phi(c,d))$ over the two
geometric progressions gives (EIS-R15.2); equivalently it is
`SDP-R18f.12` divided by $24$. Gap positivity implies $u-b-2\ge0$, and the
three factors $2^a-1$, $3^b-2^b$, and $D$ are odd. This proves
(EIS-R15.3). Under the decoded-rung hypotheses, `OAC-R18.5` gives common
prefix length $2+\nu_2(m)$, which becomes $u-b$ by (EIS-R15.3). $\square$

**Scope note.** A principal upper filter relative to an arbitrary legal ideal
can be the truncated intersection $I\cap F_{a,b}^{\mathrm{amb}}$. Equations
(EIS-R15.2)--(EIS-R15.4) do not apply to that truncated object unless the
full ambient rectangle is contained in $I$. Divisibility alone does not
produce a second decoded rung or prove containment.

## Exact Open Boundary

The results above do not prove zero avoidance. They leave open:

1. a growing-modulus version of EIS-R14 with explicit dependence on $M$;
2. a full-$D$ maximum-fiber or pointwise rooted affine-return bound;
3. legal containment or exclusion of row-scale full-$D$ neutral
   configurations after the EIS-R12 capacity gate;
4. a terminating or canonical refinement quotient for exact integer-mass
   aliases;
5. classification of truncated principal filters and multi-generator neutral
   filters beyond EIS-R15; and
6. a target-anchored norm, recurrence, or sieve below the $c_*$ loss budget.

## Source Map

- [Constrained Rho Families](../constrained-rho-families/constrained-rho-families-results.md)
- [Signed Descent Polygon](../signed-descent-polygon/signed-descent-polygon-results.md)
- [Order-Apéry Carry](../order-apery-carry/order-apery-carry-results.md)
- [Sparse Zero-Avoidance](../sparse-zero-avoidance/sparse-zero-avoidance-results.md)
- [Tractability Boundary](../tractability-boundary/tractability-boundary-results.md)
- [Cross-Row Structure](../cross-row-structure/cross-row-structure-results.md)
- [Actual-Orbit Packing](../actual-orbit-packing/actual-orbit-packing-results.md)
