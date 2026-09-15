# Endpoint Coverage And Synchronization Results

Date: 2026-08-31

Status: active standalone theorem layer for the positive coprime legal
endpoint image; no positive-cycle exclusion claimed

This file follows the
[`Research Results File Standard`](../../../../results-file-standard.md), including
its stable-label, status, scope, derivation, and reusable-named-subresult
rules. Chronology remains in the
[`work ledger`](../work/endpoint-image-work.md); program-level strategy is governed
outside this workspace. The claim-level intake
records are the [`Direction 11 return audit`](../archive/audits/IA11-return-audit.md) and the
[`mass/target return audit`](../archive/audits/EIS-mass-return-audit.md), followed by the
[`Direction-12 return audit`](../archive/audits/EIS-D12-return-audit.md) and the
[`follow-up return audit`](../archive/audits/EIS-followup-return-audit.md), then the
[`architectural-repair audit`](../archive/audits/EIS-repair-return-audit.md) and the
[`hard-edge return audit`](../../../archive/intake-through-2026-09-09/IA-SP13.3-hard-edge-audit.md), followed by the
[`post-returns theory audit`](../../../archive/intake-through-2026-09-09/IA-post-returns-theory-audit.md).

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
[`2026-08-17-IA11-sync-compute.md`](../../../../../../working_data/endpoint-image-tractability/compute-returns/2026-08-17-IA11-sync-compute.md)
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

## EIS-R16. One-Step Singular Obstruction And Two-Step Hypocoercivity

**Status: Proved for every fixed integer $M>1$ coprime to $6$ and every
$0<p<1$. This is a Hilbert-space singular-value statement, not a
growing-modulus estimate.**

Let $\mathsf U,\mathsf V$ be the unitary permutation operators on
$\ell^2(\mathbb Z/M\mathbb Z)$ induced on point masses by

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
\tag{EIS-R16.1}
```

and put

```math
\mathsf P_p:=(1-p)\mathsf U+p\mathsf V,
\qquad
\mathcal H_0:=\mathbf1^\perp.
\tag{EIS-R16.2}
```

### EIS-R16a. Exact One-Step Singular Obstruction

**Bound Result.**

```math
\boxed{\|\mathsf P_p\|_{\mathcal H_0}=1.}
\tag{EIS-R16a.1}
```

**Proof.** Set $\mathsf W_0:=\mathsf U^{-1}\mathsf V$. It is the
permutation induced by $x\mapsto3x+1$. This permutation fixes
$-1/2\pmod M$ and has at least one other orbit, so its fixed space contains
a nonconstant mean-zero vector $f$. Then

```math
\mathsf P_pf
=\mathsf U\bigl((1-p)\mathsf I+p\mathsf W_0\bigr)f
=\mathsf Uf,
```

and $\|\mathsf P_pf\|=\|f\|$. The reverse inequality follows because
$\mathsf P_p$ is a convex combination of unitaries. $\square$

### EIS-R16b. Strict Two-Step Hypocoercivity

Define

```math
\mathsf W_1:=\mathsf U^{-1}\mathsf W_0\mathsf U,
\qquad
\mathsf A_i:=(1-p)\mathsf I+p\mathsf W_i
\quad(i=0,1).
\tag{EIS-R16b.1}
```

Then $\mathsf W_1$ is induced by $x\mapsto3x+2$, and
$\mathsf W_1\mathsf W_0^{-1}$ is induced by the unit translation
$x\mapsto x+1$.

**Bound Result.**

```math
\boxed{
\|\mathsf P_p^2\|_{\mathcal H_0}
=\|\mathsf A_1\mathsf A_0\|_{\mathcal H_0}<1.}
\tag{EIS-R16b.2}
```

Equivalently, the fixed-modulus two-step hypocoercive gap

```math
\boxed{
\gamma_2(M,p)
:=1-\|\mathsf A_1\mathsf A_0\|_{\mathcal H_0}}
\tag{EIS-R16b.3}
```

is positive.

**Proof.** The factorization
$\mathsf P_p=\mathsf U\mathsf A_0$ gives
$\mathsf P_p^2=\mathsf U^2\mathsf A_1\mathsf A_0$. Each $\mathsf A_i$ is
a contraction. Equality in the norm inequality for
$(1-p)\mathsf I+p\mathsf W_i$ holds exactly on
$\operatorname{Fix}(\mathsf W_i)$. Hence a unit vector attaining norm one
for $\mathsf A_1\mathsf A_0$ would lie in

```math
\operatorname{Fix}(\mathsf W_0)
\cap\operatorname{Fix}(\mathsf W_1).
```

But invariance under both permutations implies invariance under their
quotient, the unit translation, whose fixed space is
$\operatorname{span}\{\mathbf1\}$. No unit vector in $\mathcal H_0$ has
that property. In finite dimension the operator norm is attained, so it is
strictly below one. $\square$

**Scope note.** `EIS-R16a` rules out a conventional one-step
second-singular-value proof of growing-modulus mixing. `EIS-R16b` identifies
the correct two-step quantity but supplies no lower bound for
$\gamma_2(M,p)$ as $M\to\infty$ and no fixed-weight coefficient estimate.

## EIS-R17. Positive Endpoint Carry Certificate

**Status: Proved for every length-$n$, weight-$u$ binary word in the common
positive-determinant context.**

For $w=w_0\cdots w_{n-1}$, put

```math
r_i(w):=\#\{j>i:w_j=1\},
```

and define

```math
\operatorname{Num}_w(X)
:=
\sum_{\substack{0\le i<n\\w_i=1}}
X^i(X+1)^{r_i(w)},
\qquad
\operatorname{Det}_{n,u}(X):=X^n-(X+1)^u.
\tag{EIS-R17.1}
```

Then

```math
\operatorname{Num}_w(2)=\rho(w),
\qquad
\operatorname{Det}_{n,u}(2)=D.
\tag{EIS-R17.2}
```

If $D\mid\rho(w)$ and $x:=\rho(w)/D>0$, there is a unique polynomial

```math
\operatorname{Car}_{w,x}(X)
=\sum_{j=0}^{n-1}c_jX^j
\in\mathbb Z_{>0}[X]
```

such that

```math
\boxed{
\operatorname{Num}_w(X)
+x(X+1)^u-xX^n
=(2-X)\operatorname{Car}_{w,x}(X).}
\tag{EIS-R17.3}
```

Conversely, (EIS-R17.3) for an integer $x>0$ implies
$\rho(w)=xD$. If the left side of (EIS-R17.3) is denoted by $R_{w,x}(X)$,
then

```math
\boxed{
R_{w,x}(X)>0\ (0<X<2),
\qquad
R_{w,x}(X)<0\ (X>2),}
\tag{EIS-R17.4}
```

and

```math
\boxed{
R_{w,x}^{(k)}(2)
=-k\operatorname{Car}_{w,x}^{(k-1)}(2)<0,
\qquad 1\le k\le n.}
\tag{EIS-R17.5}
```

**Proof.** Equation (EIS-R17.2) follows term by term from the definition of
$\rho$. If $\rho(w)=xD$, then $R_{w,x}(2)=0$, so monic division by $X-2$
gives an integral polynomial $\operatorname{Car}_{w,x}$ satisfying
(EIS-R17.3). Write $R_{w,x}(X)=\sum_{j=0}^nr_jX^j$. Since $u<n$,

```math
r_j\ge0\quad(0\le j<n),
\qquad r_n=-x.
```

Coefficient comparison in (EIS-R17.3) gives

```math
2c_0=r_0,
\qquad
2c_j-c_{j-1}=r_j\quad(1\le j<n),
\qquad
c_{n-1}=x.
```

Here $r_0\ge x>0$, so induction gives $c_j>0$ for every $j$. Division gives
uniqueness. Conversely, evaluation of (EIS-R17.3) at $2$ gives
$\rho(w)=xD$. Positivity of the carry polynomial on $X>0$ proves
(EIS-R17.4), and differentiating $(2-X)\operatorname{Car}_{w,x}(X)$ at
$X=2$ proves (EIS-R17.5). $\square$

**Discussion.** The carry polynomial is a positive global state certificate.
Its sign and derivative conditions are consequences of closure, not an
independent zero exclusion.

## EIS-R18. Ambient Pascal Presentation And Formal Alias Normal Form

**Status: Proved in the extended ambient lattice below. Legal-domain
connectivity and positive set-valued confluence are not claimed.**

Let

```math
\mathscr A_u^{\mathrm{Pas}}
:=
\{(a,b)\in\mathbb Z\times\mathbb Z_{\ge0}:u+a-b\ge0\},
```

and let $\mathscr G_u^{\mathrm{Pas}}$ be the free abelian group on basis
$\mathbf e_{a,b}$ indexed by $\mathscr A_u^{\mathrm{Pas}}$. Define

```math
\operatorname{Pas}_u(\mathbf e_{a,b})
:=X^{u+a-b}(X+1)^b
\in\mathbb Z[X].
\tag{EIS-R18.1}
```

Then

```math
\boxed{
\ker\operatorname{Pas}_u
=
\left\langle
\mathbf e_{a,b}-\mathbf e_{a,b-1}-\mathbf e_{a-1,b-1}
:(a,b)\in\mathscr A_u^{\mathrm{Pas}},\ b\ge1
\right\rangle.}
\tag{EIS-R18.2}
```

Orienting every displayed relation toward smaller $b$ terminates and is
confluent. Its unique normal form on a basis element is

```math
\boxed{
\operatorname{NF}_u^{\mathrm{Pas}}(\mathbf e_{a,b})
=
\sum_{j=0}^b\binom bj\mathbf e_{a-j,0}.}
\tag{EIS-R18.3}
```

For a finite signed configuration $\xi$ of actual Frobenius cells, identify
its cell coefficients with an element of $\mathscr G_u^{\mathrm{Pas}}$.
Then

```math
\operatorname{Pas}_u(\xi)(2)=24S_+(\xi).
\tag{EIS-R18.4}
```

For every $m\in\mathbb Z$,

```math
\boxed{
S_+(\xi)=mD
\iff
\operatorname{Pas}_u(\xi)(X)
-24m\operatorname{Det}_{n,u}(X)
=(X-2)H_{\xi,m}(X)}
\tag{EIS-R18.5}
```

for a unique $H_{\xi,m}\in\mathbb Z[X]$. Thus the mutually exclusive
cases

```math
\begin{aligned}
\operatorname{Pas}_u(\xi)&=0,
&&\text{formal Pascal alias},\\
\operatorname{Pas}_u(\xi)&\ne0,
\quad \operatorname{Pas}_u(\xi)(2)=0,
&&\text{nonformal evaluation alias},\\
\operatorname{Pas}_u(\xi)(2)&=24mD,
\quad m\ne0,
&&\text{nonzero full-$D$ wrap}
\end{aligned}
\tag{EIS-R18.6}
```

separate ambient formal identities from equality only at $X=2$ and from a
nonzero determinant wrap.

**Proof.** The binomial identity proves the local relation and repeated
expansion gives (EIS-R18.3). Every expansion lowers $b$, so it terminates.
The boundary images are the distinct monomials
$\operatorname{Pas}_u(\mathbf e_{a,0})=X^{u+a}$; hence a boundary normal
form belongs to the kernel only when every coefficient is zero. This proves
uniqueness, confluence, and (EIS-R18.2). Equation (EIS-R18.4) is
`EIS-R6.1`. Evaluating at $2$ and dividing by the monic polynomial $X-2$
proves (EIS-R18.5). $\square$

**Scope note.** `EIS-R7.1` is a legal positive instance of the local Pascal
relation. Equality of the ambient normal form is necessary for connectivity
by those moves, but no converse holds without a legal path; an ambient
expansion may use ghost boundary cells or illegal intermediate supports.

## EIS-R19. Reverse-Run Jet And Ending-Zero Target Identity

**Status: Proved for every binary word of fixed length and weight; the target
identity assumes the word ends in zero.**

Write a word with $z$ zeros as

```math
w
=1^{\nu_z}0\,1^{\nu_{z-1}}0\cdots1^{\nu_1}0\,1^{\nu_0},
\qquad
\sum_{q=0}^z\nu_q=u,
```

and put

```math
U_q^{\mathrm{suf}}:=\sum_{r=0}^q\nu_r,
\qquad U_{-1}^{\mathrm{suf}}:=0.
\tag{EIS-R19.1}
```

Using an explicitly local reciprocal indeterminate $T$, define

```math
\operatorname{Rev}_w(T)
:=
\sum_{\substack{0\le i<n\\w_i=1}}
T^{\#\{j>i:w_j=0\}}
(1+T)^{\#\{j>i:w_j=1\}}.
\tag{EIS-R19.2}
```

Then

```math
\boxed{
\operatorname{Num}_w(X)
=X^{n-1}\operatorname{Rev}_w(1/X),}
\tag{EIS-R19.3}
```

and

```math
\boxed{
\operatorname{Rev}_w(T)
=
\sum_{q=0}^z
T^q(1+T)^{U_{q-1}^{\mathrm{suf}}}
\sum_{r=0}^{\nu_q-1}(1+T)^r.}
\tag{EIS-R19.4}
```

The jet

```math
\boxed{
\operatorname{Rev}_w(T)\bmod T^{z+1}}
\tag{EIS-R19.5}
```

uniquely determines $\nu_0,\ldots,\nu_z$, and therefore $w$.

If $w$ ends in zero, so $\nu_0=0$, then

```math
\boxed{
\rho(w)+D
=2^{n-1}
\sum_{q=0}^{z-1}
2^{-q}\left(\frac32\right)^{U_q^{\mathrm{suf}}}.}
\tag{EIS-R19.6}
```

Consequently, $\rho(w)=xD$ is equivalent to

```math
\boxed{
\sum_{q=0}^{z-1}
2^{-q}\left(\frac32\right)^{U_q^{\mathrm{suf}}}
=2(x+1)\left(1-\frac{3^u}{2^n}\right).}
\tag{EIS-R19.7}
```

**Proof.** A one-bit at position $i$ has
$n-1-i$ symbols after it. Splitting those symbols into zeros and ones proves
(EIS-R19.3), and grouping one-bits by their number $q$ of following zeros
proves (EIS-R19.4). After the terms with indices below $q$ are known, the
coefficient of $T^q$ in the residual is $\nu_q$. Induction proves
(EIS-R19.5).

At $T=1/2$, the $q$th inner geometric sum in (EIS-R19.4) equals

```math
2\left[
\left(\frac32\right)^{\nu_q}-1
\right].
```

Summation by parts, using $\nu_0=0$ and
$U_z^{\mathrm{suf}}=u$, cancels the terminal $3^u$ contribution against
$D=2^n-3^u$ and gives (EIS-R19.6). Division by $2^{n-1}$ proves
(EIS-R19.7). $\square$

**Discussion.** The complete depth-$z$ jet is an exact serialization of the
word. This theorem does not prove that a shorter linear jet causes an
entropy collapse.

## EIS-R20. Prefix-Cylinder Capacity And Target Quotient Pinning

**Status: Proved for arbitrary rooted fixed-weight words in the common
positive-determinant context. The asymptotic clause additionally imports the
decoded-cycle state bound of `RWZ-R29a`.**

Let

```math
w=ps,
\qquad
v=pt
```

be distinct length-$n$, weight-$u$ words with
$\rho(w)\equiv\rho(v)\pmod D$. Suppose the common prefix $p$ has length
$k$ and weight $A$, and put

```math
N:=n-k,
\qquad
U:=u-A,
\qquad
Q:=N-U.
\tag{EIS-R20.1}
```

**Bound Result.** Necessarily $1\le U\le N-1$ and

```math
\boxed{
D
\le|\rho(s)-\rho(t)|
\le(2^Q-1)(3^U-2^U)
<2^{N+U}.}
\tag{EIS-R20.2}
```

With the weighted prefix depth

```math
\operatorname{pdepth}(p):=k+A,
\tag{EIS-R20.3}
```

this implies

```math
\boxed{
\operatorname{pdepth}(p)
<n+u-\log_2D.}
\tag{EIS-R20.4}
```

Equivalently, if $2^{N+U}\le D$, a fixed prefix cylinder contains at most
one completion in any one endpoint fiber.

Now suppose $\rho(w)=xD$ with $x\in\mathbb Z_{>0}$. Then

```math
xD=3^U\rho(p)+2^k\rho(s),
```

so

```math
\boxed{
x\equiv D^{-1}3^U\rho(p)\pmod{2^k}.}
\tag{EIS-R20.5}
```

For fixed $(k,A)$, the map

```math
p\longmapsto\rho(p)\pmod{2^k}
\tag{EIS-R20.6}
```

is injective. Hence, if $0<x<2^k$, the data $(k,A,x)$ determine $p$.
They then determine the exact suffix numerator

```math
y:=\rho(s)
=\frac{xD-3^U\rho(p)}{2^k}.
\tag{EIS-R20.7}
```

The suffix is recovered without branching by repeatedly setting
$b:=y\bmod2$ and applying

```math
\boxed{
\begin{cases}
b=0:&y\leftarrow y/2,\\[1mm]
b=1:&y\leftarrow(y-3^{U-1})/2,
\quad U\leftarrow U-1,
\end{cases}}
\tag{EIS-R20.8}
```

with rejection at a negative or nonintegral state and final acceptance only
at $(y,U)=(0,0)$.

No full-determinant family conclusion follows from this conditional pinning
criterion without an independent theorem placing the state below the dyadic
prefix modulus on that family.

**Proof.** Concatenation gives

```math
\rho(ps)=3^U\rho(p)+2^k\rho(s),
\qquad
\rho(pt)=3^U\rho(p)+2^k\rho(t).
```

Since $D$ is odd, the common endpoint implies
$D\mid\rho(s)-\rho(t)$. The rooted integer numerator is injective by the
successive parity decoder proved in `RWZ-R20`, so the difference is nonzero.
For a length-$N$, weight-$U$ word, the exact endpoint interval is

```math
3^U-2^U
\le\rho(s)
\le2^Q(3^U-2^U).
```

This proves (EIS-R20.2), and (EIS-R20.4) follows because
$Q+2U=N+U$. Reducing the target identity modulo $2^k$ proves
(EIS-R20.5). For fixed prefix weight, its parity determines the first bit;
subtracting $3^{A-1}$ when that bit is one and dividing by $2$ recursively
proves (EIS-R20.6). The same decoder gives (EIS-R20.8). The final asymptotic
claim follows from `RWZ-R29a.1`--`RWZ-R29a.2` and $D=2^{n-o(n)}$.
$\square$

**Scope note.** The uniqueness conclusion is cylinder-local. The theorem
does not exclude several prefixes of different length or weight in one
endpoint fiber, and $x$ pins a prefix only after $(k,A)$ are fixed. It does
not prove that the uniquely decoded completion fails legality or cyclic
closure.

## EIS-R21. Distinct-Replica Collision Threshold

**Status: The falling-factorial exclusion criterion is proved for every
coprime positive row. The entropy formula is a benchmark scale, not a bound
on the actual collision count.**

For the rooted endpoint code modulo $D$, put

```math
N_r:=N_{\rho,D}^{\mathrm{root}}(r),
\qquad
\operatorname{Col}^{\ne}_q(\rho;D)
:=\sum_{r\bmod D}(N_r)_q,
\tag{EIS-R21.1}
```

where $(m)_q=m(m-1)\cdots(m-q+1)$. Thus
$\operatorname{Col}^{\ne}_q(\rho;D)$ counts ordered $q$-tuples of distinct
rooted words in a common endpoint fiber.

**Bound Result.** If a positive coprime cycle exists and $q\le n$, then

```math
\boxed{
\operatorname{Col}^{\ne}_q(\rho;D)\ge(n)_q.}
\tag{EIS-R21.2}
```

Consequently, for $n\ge21$,

```math
\boxed{
\operatorname{Col}^{\ne}_{21}(\rho;D)<(n)_{21}
\Longrightarrow
\text{no positive cycle on the row}.}
\tag{EIS-R21.3}
```

Along the near-critical families of `EIS-R10`, for every fixed $q$,

```math
\boxed{
\frac{\binom nu^q}{D^{q-1}}
=2^{(1-qc_*)n+o(n)},
\qquad
c_*=0.0500444728116696\ldots.}
\tag{EIS-R21.4}
```

In particular,

```math
1-19c_*=0.0491550\ldots,
\qquad
1-20c_*=-0.000889456\ldots,
\qquad
1-21c_*=-0.050933929\ldots.
\tag{EIS-R21.5}
```

Thus $q=20$ is the first integer order at which the random-code benchmark
is subcritical, while $q=21$ has the larger displayed exponential margin.

**Proof.** `EIS-R1` gives $n$ distinct rooted rotations of a coprime cycle,
all in the zero fiber. Their ordered distinct $q$-tuples contribute $(n)_q$
to (EIS-R21.1), proving (EIS-R21.2)--(EIS-R21.3). Equation (EIS-R21.4)
follows from
$\binom nu=2^{(1-c_*)n+o(n)}$ and $D=2^{n-o(n)}$; direct substitution gives
(EIS-R21.5). $\square$

**Scope note.** By `EIS-R3`, this collision statistic is target-blind. The
benchmark does not estimate the actual count, and formal aliases or reused
modular cores can dominate high-order collisions. A useful inverse theorem
would have to control those degeneracies before applying (EIS-R21.3).

## EIS-R22. Critical-Cylinder Partition And Forced Triple

**Status: Proved in the common positive coprime context. The type-count and
forced-triple conclusions additionally assume the inequalities stated in
EIS-R22b.**

Put

```math
d_2(D):=n-\log_2D,
\qquad
\operatorname{CritDepth}(D)
:=n+u-\log_2D
=u+d_2(D).
\tag{EIS-R22.1}
```

For a rooted word $w$, let $p_*(w)$ be its first prefix satisfying

```math
\operatorname{pdepth}(p_*(w))
\ge\operatorname{CritDepth}(D).
```

Define

```math
\begin{aligned}
\sigma_*(w)&:=\operatorname{pdepth}(p_*(w)),\\
k_*(w)&:=|p_*(w)|,\\
\operatorname{ctype}_D(w)&:=(\sigma_*(w),k_*(w)).
\end{aligned}
\tag{EIS-R22.2}
```

### EIS-R22a. First-Critical Cylinder Uniqueness

If $\operatorname{ctype}_D(w)=(\sigma,k)$ and

```math
A:=\sigma-k,
\qquad
N:=n-k,
\qquad
U:=u-A,
\tag{EIS-R22a.1}
```

then

```math
\boxed{
\sigma
\in
\left\{
\left\lceil\operatorname{CritDepth}(D)\right\rceil,
\left\lceil\operatorname{CritDepth}(D)\right\rceil+1
\right\},}
\tag{EIS-R22a.2}
```

and

```math
\boxed{
N+U
=n+u-\sigma
\le\log_2D.}
\tag{EIS-R22a.3}
```

Consequently,

```math
\boxed{
\operatorname{diam}_{\rho}(N,U)
:=(2^{N-U}-1)(3^U-2^U)
<D,}
\tag{EIS-R22a.4}
```

and the fixed prefix $p_*(w)$ has at most one length-$N$, weight-$U$
completion in the rooted zero fiber.

**Proof.** Weighted prefix depth increases by one after a zero and by two
after a one, proving (EIS-R22a.2). Equation (EIS-R22a.3) is the definition
of $\operatorname{CritDepth}(D)$. Result `EIS-R20.2` gives

```math
\operatorname{diam}_{\rho}(N,U)<2^{N+U}\le D,
```

and the cylinder-local uniqueness follows from the same result. $\square$

### EIS-R22b. Critical-Type Count And Triple Forcing

Assume

```math
\log_2D>z+2,
\qquad
u-z>2,
\tag{EIS-R22b.1}
```

and put

```math
h:=\left\lceil\operatorname{CritDepth}(D)\right\rceil.
```

For each $\sigma\in\{h,h+1\}$, every feasible critical type
$(\sigma,k)$ satisfies

```math
\boxed{
\left\lceil\frac{\sigma}{2}\right\rceil
\le k\le
\left\lfloor\frac{z+\sigma}{2}\right\rfloor.}
\tag{EIS-R22b.2}
```

The total number of critical types obeys

```math
\boxed{
\left|\left\{
\operatorname{ctype}_D(w):w\in\{0,1\}_{n,u}
\right\}\right|
\le z+1,}
\tag{EIS-R22b.3}
```

where $\{0,1\}_{n,u}$ denotes the length-$n$, weight-$u$ rooted language.

**Bound Result.** If a positive cycle exists, then three distinct rooted
rotations of its primitive necklace have one common critical type.

**Proof.** The inequalities $0\le A\le k$ and $0\le U\le N$, together with
(EIS-R22b.1), reduce to (EIS-R22b.2). For fixed $\sigma$, the number of
integers in that interval is

```math
\left\lfloor\frac{z+\sigma}{2}\right\rfloor
-\left\lceil\frac{\sigma}{2}\right\rceil+1.
```

The two counts at consecutive $\sigma$ sum to $z+1$, for either parity of
$z$, proving (EIS-R22b.3). By `EIS-R1`, a coprime zero necklace has $n$
distinct rooted rotations in the zero fiber. Since
$n=u+z>2(z+1)$, one of at most $z+1$ types contains at least three of those
roots. $\square$

### EIS-R22c. Intrinsic Critical Target Moments

For a feasible type $\vartheta$, define

```math
\begin{aligned}
\mathcal Z_D^{\mathrm{crit}}(\vartheta)
&:=
\left\{
w\in\{0,1\}_{n,u}:
D\mid\rho(w),\
\operatorname{ctype}_D(w)=\vartheta
\right\},\\
H_D^{\mathrm{crit}}(\vartheta)
&:=\left|\mathcal Z_D^{\mathrm{crit}}(\vartheta)\right|.
\end{aligned}
\tag{EIS-R22c.1}
```

Then

```math
\boxed{
N_{\rho,D}^{\mathrm{root}}(0)
=
\sum_{\vartheta}H_D^{\mathrm{crit}}(\vartheta).}
\tag{EIS-R22c.2}
```

For $q\ge2$, the target-anchored distinct critical moment is

```math
\boxed{
\operatorname{CritCol}^{\ne}_q(0;D)
:=
\sum_{\vartheta}
\left(H_D^{\mathrm{crit}}(\vartheta)\right)_q.}
\tag{EIS-R22c.3}
```

If $\mathfrak N$ ranges over rooted-rotation necklaces in the zero fiber,
put

```math
H_D^{\mathrm{cyc}}(\vartheta,\mathfrak N)
:=
\#\left\{
\text{roots of }\mathfrak N
\text{ having type }\vartheta
\right\},
\tag{EIS-R22c.4}
```

and

```math
\operatorname{CycCritCol}^{\ne}_3(0;D)
:=
\sum_{\mathfrak N}\sum_{\vartheta}
\left(H_D^{\mathrm{cyc}}(\vartheta,\mathfrak N)\right)_3.
\tag{EIS-R22c.5}
```

Under (EIS-R22b.1),

```math
\boxed{
\text{a zero necklace exists}
\iff
\operatorname{CycCritCol}^{\ne}_3(0;D)>0.}
\tag{EIS-R22c.6}
```

**Proof.** Every rooted word has exactly one first-critical type, proving
(EIS-R22c.2)--(EIS-R22c.3). The forward implication in (EIS-R22c.6) is
`EIS-R22b`; the reverse implication is immediate from the definition of the
sum over zero necklaces. $\square$

**Scope note.** The partition (EIS-R22c.2) is intrinsic and does not use a
gauge or alias choice. The necklace statistic is a cycle-specific counting
interface, but it already presupposes the zero set and its necklace
partition; (EIS-R22c.6) is not an independent algorithm for detecting zero.

## EIS-R23. Critical Matching And Bi-Adic State Synchronization

**Status: Proved in the common positive coprime context. Prefix matching
assumes (EIS-R23.1); the list-two criterion also assumes EIS-R22b.1; absolute
state pinning assumes the explicit inequality in EIS-R23d.**

Assume

```math
z>2d_2(D)+2.
\tag{EIS-R23.1}
```

Fix a critical type $\vartheta=(\sigma,k)$ and put

```math
A:=\sigma-k,
\qquad
N:=n-k,
\qquad
U:=u-A.
\tag{EIS-R23.2}
```

Let $\operatorname{Pref}_D(\vartheta)$ be the length-$k$, weight-$A$
prefixes whose first critical crossing has type $\vartheta$, and let

```math
\mathcal W_{N,U}:=\{s\in\{0,1\}^N:|s|_1=U\}.
```

### EIS-R23a. Injective Critical Matching

Define

```math
\begin{aligned}
\operatorname{PreRes}_D(\vartheta)
&:=
\left\{
3^U\rho(p)\bmod D:
p\in\operatorname{Pref}_D(\vartheta)
\right\},\\
\operatorname{SufRes}_D(\vartheta)
&:=
\left\{
-2^k\rho(s)\bmod D:
s\in\mathcal W_{N,U}
\right\}.
\end{aligned}
\tag{EIS-R23a.1}
```

Both displayed parametrizations are injective, and

```math
\boxed{
H_D^{\mathrm{crit}}(\vartheta)
=
\left|
\operatorname{PreRes}_D(\vartheta)
\cap
\operatorname{SufRes}_D(\vartheta)
\right|.}
\tag{EIS-R23a.2}
```

Each intersection residue determines exactly one prefix and one suffix.

**Bound Result.** Under (EIS-R22b.1) and (EIS-R23.1), any theorem proving

```math
\boxed{
H_D^{\mathrm{crit}}(\vartheta)\le2
\quad\text{for every critical type }\vartheta}
\tag{EIS-R23a.3}
```

excludes a positive cycle.

**Proof.** First crossing gives
$\sigma<\operatorname{CritDepth}(D)+2$. Assumption (EIS-R23.1) therefore
implies $\sigma<\log_2D$. Applying `EIS-R20.2` to two length-$k$,
weight-$A$ prefixes gives

```math
|\rho(p)-\rho(q)|
\le\operatorname{diam}_{\rho}(k,A)
<2^{k+A}
=2^\sigma
<D,
```

so the prefix residue map is injective. `EIS-R22a` gives the suffix
injection. The concatenation identity

```math
\rho(ps)=3^U\rho(p)+2^k\rho(s)
```

proves (EIS-R23a.2). Finally, (EIS-R22b.3) and (EIS-R23a.3) give
$N_{\rho,D}^{\mathrm{root}}(0)\le2(z+1)<n$, contradicting the $n$ rooted
zeros of a cycle. $\square$

### EIS-R23b. Two-Sided State Congruence

If $w=ps$ is a target word of type $\vartheta$ and
$x:=\rho(w)/D$, then

```math
\boxed{
x\equiv-3^{-A}\rho(p)\pmod{2^k},
\qquad
x\equiv2^{k-n}\rho(s)\pmod{3^U}.}
\tag{EIS-R23b.1}
```

Thus $(p,s)$ determines $x$ modulo $2^k3^U$.

**Proof.** Reduce
$xD=3^U\rho(p)+2^k\rho(s)$ first modulo $2^k$ and then modulo $3^U$.
Use

```math
D\equiv-3^u\pmod{2^k},
\qquad
D\equiv2^n\pmod{3^U},
```

and $A=u-U$. The two moduli are coprime, so the Chinese remainder theorem
gives the final claim. $\square$

### EIS-R23c. Exact Dyadic Genealogy

For distinct length-$k$, weight-$A$ words $p,q$,

```math
\boxed{
\nu_2(\rho(p)-\rho(q))
=\operatorname{lcp}(p,q).}
\tag{EIS-R23c.1}
```

Consequently, if $p_is_i$ and $p_js_j$ are distinct target words of one
critical type, with states $x_i,x_j$, then

```math
\boxed{
\nu_2(x_i-x_j)
=\operatorname{lcp}(p_i,p_j).}
\tag{EIS-R23c.2}
```

**Proof.** Remove the common prefix of length $\ell$. Concatenation factors
$\rho(p)-\rho(q)$ by $2^\ell$. The first remaining bits differ, while the
remaining suffixes have equal weight, so their numerator difference is odd.
This proves (EIS-R23c.1). Distinct zero words in one first-critical cylinder
are impossible by `EIS-R22a`, hence $p_i\ne p_j$ and their common-prefix
length is below $k$. Subtract the two dyadic congruences in (EIS-R23b.1);
the odd unit preserves the valuation below $k$, proving (EIS-R23c.2).
$\square$

### EIS-R23d. Absolute Bi-Adic State Pinning

Let $\lambda_3:=\log_2 3$. Every target state satisfies

```math
\boxed{
0<x
<
\frac{2^z3^u}{D}
=2^{(\lambda_3-1)u+d_2(D)}.}
\tag{EIS-R23d.1}
```

**Bound Result.** If

```math
\boxed{
(3-\lambda_3)u
>
(\lambda_3+1)d_2(D)+2(\lambda_3-1),}
\tag{EIS-R23d.2}
```

then every critical type satisfies

```math
\boxed{
2^k3^U
>2^{(\lambda_3-1)u+d_2(D)}
>x.}
\tag{EIS-R23d.3}
```

The two congruences in (EIS-R23b.1) therefore determine the actual positive
integer $x$, not only its residue. In particular, (EIS-R23d.2) holds
eventually along every family with $d_2(D)=o(u)$.

**Proof.** The exact maximum numerator is
$2^z(3^u-2^u)<2^z3^u$, which proves (EIS-R23d.1). Since
$k\ge\sigma/2$ and
$\sigma< u+d_2(D)+2$,

```math
\begin{aligned}
\log_2(2^k3^U)
&=k+\lambda_3(u-\sigma+k)\\
&\ge\lambda_3u-\frac{\lambda_3-1}{2}\sigma\\
&>
\frac{1+\lambda_3}{2}u
-\frac{\lambda_3-1}{2}(d_2(D)+2).
\end{aligned}
```

Condition (EIS-R23d.2) makes this last expression exceed
$(\lambda_3-1)u+d_2(D)$, proving (EIS-R23d.3). The CRT interval then has at
most one positive representative below the state ceiling. $\square$

**Discussion.** `EIS-R23` turns each critical type into an intersection of
two injective recursive codes and synchronizes the state in dyadic and
ternary coordinates. It does not prove the open list-two bound, classify a
three-point intersection, or show that the uniquely reconstructed state
fails legality or cyclic closure.

## EIS-R24. Rooted Cyclic Critical Correlation And Wrap-Safe Synchronization

**Status: Proved in the common positive coprime context. The detection and
closest-pair conclusions additionally assume the displayed hypotheses.**

For a rooted word $w$, let $w^{(j)}$ denote its left cyclic rotation by
$j$ places and put

```math
Z_D(w):=\mathbf1_{\{D\mid\rho(w)\}}.
```

### EIS-R24a. Rooted Same-Necklace Triple Detector

Define directly on rooted words

```math
\operatorname{RotCritCol}^{\ne}_3(0;D)
:=
\frac16
\sum_{w\in\{0,1\}_{n,u}}
\sum_{\substack{i,j\in\mathbb Z/n\mathbb Z\setminus\{0\}\\i\ne j}}
Z_D(w)Z_D(w^{(i)})Z_D(w^{(j)})
\mathbf1_{\{
\operatorname{ctype}_D(w)
=\operatorname{ctype}_D(w^{(i)})
=\operatorname{ctype}_D(w^{(j)})
\}}.
\tag{EIS-R24a.1}
```

Then

```math
\boxed{
\operatorname{RotCritCol}^{\ne}_3(0;D)
=
\sum_{\mathfrak N}\sum_{\vartheta}
\binom{H_D^{\mathrm{cyc}}(\vartheta,\mathfrak N)}3
=\frac16\operatorname{CycCritCol}^{\ne}_3(0;D).}
\tag{EIS-R24a.2}
```

**Bound Result.** Under (EIS-R22b.1),

```math
\boxed{
\operatorname{RotCritCol}^{\ne}_3(0;D)>0
\iff
N_{\rho,D}^{\mathrm{root}}(0)>0.}
\tag{EIS-R24a.3}
```

**Proof.** Coprimality makes every necklace primitive. For each unordered
triple of distinct roots, (EIS-R24a.1) chooses its base root in three ways
and orders the other two in two ways, so division by $6$ proves
(EIS-R24a.2). Under (EIS-R22b.1), `EIS-R22b` gives at most $z+1$ types and
$n>2(z+1)$; every zero necklace therefore supplies three roots of one type.
The reverse implication in (EIS-R24a.3) is immediate from the rooted sum.
$\square$

### EIS-R24b. Intrinsic Cyclic Arcs And A No-Wrap Pair

Let three cuts $r_1,r_2,r_3\in\mathbb Z/n\mathbb Z$ of one cyclic word have
one critical type $\vartheta=(\sigma,k)$. At a cut $r$, let $P_r$ be the
cyclic interval of length $k$ beginning at $r$, and let $S_r$ be its cyclic
complement. For any two cuts, the distinct members of

```math
\{r,r+k,s,s+k\}\subseteq\mathbb Z/n\mathbb Z
\tag{EIS-R24b.1}
```

partition the word into cyclic arcs; $P_r,S_r,P_s,S_s$ are concatenations
of consecutive arcs. This formulation includes overlap, disjoint, and
wrapped placements.

Every feasible critical type satisfies

```math
k
\le\frac{z+\sigma}{2}
<\frac{n+d_2(D)+2}{2}.
\tag{EIS-R24b.2}
```

Among three cuts, one adjacent cyclic separation obeys $d\le n/3$.
Consequently,

```math
\boxed{
d_2(D)\le\frac n3-2
\Longrightarrow
d+k<n}
\tag{EIS-R24b.3}
```

for a closest pair, so that pair admits a nonwrapped linear representative.

**Proof.** The arc statement is the cyclic endpoint partition. Inequality
(EIS-R24b.2) follows from (EIS-R22b.2) and
$\sigma< u+d_2(D)+2$. The closest-pair bound and
$d_2(D)+2\le n/3$ give $d+k<n$. $\square$

**Scope note.** The rooted correlation is computationally defined without
first constructing a zero-necklace partition, but remains an exact detection
reformulation rather than an estimate. The arc decomposition and no-wrap
pair do not supply a contradiction or a legal cell configuration.

## EIS-R25. Rooted Inversion-Rectangle Numerator Circuit

**Status: Proved for every fixed-weight rooted binary word in the ambient
Pascal lattice. No legal Frobenius-cell rectification is claimed.**

Let

```math
\mathscr R_{u,z}^{\square}:=\{1,\ldots,z\}\times\{1,\ldots,u\}.
```

Label the zeros of $w$ from left to right by $Z_1,\ldots,Z_z$ and its ones
from right to left by $O_1,\ldots,O_u$. Define

```math
\operatorname{RectInv}(w)
:=
\{(a,b)\in\mathscr R_{u,z}^{\square}:Z_a\text{ occurs before }O_b\},
\tag{EIS-R25.1}
```

and the theorem-local rectangle weight

```math
\operatorname{wt}^{\square}_u(a,b)
:=2^{u+a-b-1}3^{b-1}.
\tag{EIS-R25.2}
```

### EIS-R25a. Exact Rooted Diagram

```math
\boxed{
\rho(w)
=3^u-2^u
+\sum_{(a,b)\in\operatorname{RectInv}(w)}
\operatorname{wt}^{\square}_u(a,b).}
\tag{EIS-R25a.1}
```

Equivalently, identifying rectangle cells with ambient Pascal basis elements,

```math
\boxed{
X(X+1)
\left(
\operatorname{Num}_w(X)-((X+1)^u-X^u)
\right)
=(X-1)
\operatorname{Pas}_u(\mathbf1_{\operatorname{RectInv}(w)})(X).}
\tag{EIS-R25a.2}
```

**Proof.** The word $1^u0^z$ has empty inversion rectangle and numerator
$3^u-2^u$. Interchanging an adjacent $10$ to $01$, with exchanged labels
$Z_a,O_b$, adds exactly the cell $(a,b)$ and changes the integer numerator
by (EIS-R25.2). The same interchange changes the polynomial numerator by

```math
\frac{X-1}{X(X+1)}X^{u+a-b}(X+1)^b,
```

which proves (EIS-R25a.2) by an adjacent-interchange path. $\square$

### EIS-R25b. Pair Wrap And Primitive Three-Root Alias

For two target words $v,w$ with $\rho(v)=x_vD$ and $\rho(w)=x_wD$, put

```math
\xi_{v,w}^{\square}
:=
\mathbf1_{\operatorname{RectInv}(v)}
-\mathbf1_{\operatorname{RectInv}(w)}.
\tag{EIS-R25b.1}
```

Then

```math
\boxed{
\sum_{a,b}(\xi_{v,w}^{\square})_{a,b}
\operatorname{wt}^{\square}_u(a,b)
=(x_v-x_w)D,}
\tag{EIS-R25b.2}
```

and

```math
\boxed{
\operatorname{Pas}_u(\xi_{v,w}^{\square})(2)
=6(x_v-x_w)D.}
\tag{EIS-R25b.3}
```

For three distinct target words ordered by $x_1<x_2<x_3$, let

```math
g:=\gcd(x_2-x_1,x_3-x_2),
```

```math
(c_1,c_2,c_3)
:=
\frac1g(x_3-x_2,-(x_3-x_1),x_2-x_1).
\tag{EIS-R25b.4}
```

The primitive circuit

```math
\xi_{\mathcal T}^{\square}
:=
\sum_{i=1}^3c_i\mathbf1_{\operatorname{RectInv}(w_i)}
\tag{EIS-R25b.5}
```

satisfies

```math
\boxed{
\sum_ic_i=0,
\qquad
\sum_ic_ix_i=0,
\qquad
\operatorname{Pas}_u(\xi_{\mathcal T}^{\square})(2)=0.}
\tag{EIS-R25b.6}
```

**Proof.** Subtract (EIS-R25a.1) and (EIS-R25a.2) to obtain
(EIS-R25b.2)--(EIS-R25b.3). The coefficients in (EIS-R25b.4) give the two
displayed scalar cancellations; apply (EIS-R25a.2) and evaluate at $2$.
$\square$

**Scope note.** The rectangle includes boundary and nonlegal cells. Its
$a$-coordinate must not be identified with the reflected cap coordinate
$z-a$ while retaining the same Pascal weight. Thus (EIS-R25b.6) is an
ambient evaluation alias, not a formal Pascal alias, a signed configuration
on $P_{u,z}$, a second legal zero, or a neutral containment.

## EIS-R26. Rational Carry Torsor And Cofactor Denominator

**Status: Proved for every length-$n$, weight-$u$ rooted binary word in the
common positive-determinant context.**

For $w\in\{0,1\}_{n,u}$ put

```math
x_w:=\frac{\rho(w)}D\in\mathbb Q_{>0},
\qquad
\operatorname{Car}^{\mathbb Q}_w(X)
:=
\frac{\operatorname{Num}_w(X)-x_w\operatorname{Det}_{n,u}(X)}{2-X}.
\tag{EIS-R26.1}
```

Define the row carry kernel and numerator divided difference by

```math
\operatorname{CarKer}_{n,u}(X)
:=
\frac{D-\operatorname{Det}_{n,u}(X)}{2-X},
\qquad
\operatorname{NumDD}_w(X)
:=
\frac{\operatorname{Num}_w(X)-\rho(w)}{2-X}.
\tag{EIS-R26.2}
```

Both are integral polynomials, and

```math
\boxed{
\operatorname{Car}^{\mathbb Q}_w
=\operatorname{NumDD}_w
+\frac{\rho(w)}D\operatorname{CarKer}_{n,u}.}
\tag{EIS-R26.3}
```

### EIS-R26a. Positive Primitive Row Kernel

```math
\boxed{
\operatorname{CarKer}_{n,u}(X)
=
\sum_{j=0}^{n-1}2^{n-1-j}X^j
-
\sum_{h=0}^{u-1}3^{u-1-h}(X+1)^h
\in\mathbb Z_{>0}[X],}
\tag{EIS-R26a.1}
```

and its leading coefficient is one.

**Proof.** The two geometric divided differences in (EIS-R26.2) give the
displayed expansion. For $0\le j<u$, the coefficient contributed by the
second sum is

```math
B_j:=\sum_{h=j}^{u-1}3^{u-1-h}\binom hj
<3^{u-1-j}\sum_{r\ge0}\binom{r+j}{j}3^{-r}
=\frac{3^u}{2^{j+1}}
<2^{n-j-1}.
```

For $j\ge u$ the second sum contributes zero. Every coefficient is therefore
positive, and the coefficient of $X^{n-1}$ is one. $\square$

### EIS-R26b. Exact Carry-Coset Order

For $F\in\mathbb Q[X]$, let

```math
\operatorname{den}(F)
:=\min\{c\in\mathbb Z_{>0}:cF\in\mathbb Z[X]\}.
```

Define the rooted target cofactor

```math
\operatorname{Cof}_D(w):=\frac D{\gcd(D,\rho(w))}.
\tag{EIS-R26b.1}
```

Then

```math
\boxed{
\operatorname{Car}^{\mathbb Q}_w\in\mathbb Q_{>0}[X],
\qquad
\operatorname{den}(\operatorname{Car}^{\mathbb Q}_w)
=\operatorname{Cof}_D(w).}
\tag{EIS-R26b.2}
```

Consequently,

```math
\boxed{
D\mid\rho(w)
\iff
\operatorname{Car}^{\mathbb Q}_w\in\mathbb Z_{>0}[X].}
\tag{EIS-R26b.3}
```

If $r\in\{0,\ldots,D-1\}$, then

```math
\boxed{
\rho(w)\equiv r\pmod D
\Longrightarrow
\operatorname{Car}^{\mathbb Q}_w
\in
\frac rD\operatorname{CarKer}_{n,u}+\mathbb Z[X].}
\tag{EIS-R26b.4}
```

The additive order of this coset in $\mathbb Q[X]/\mathbb Z[X]$ is
$D/\gcd(D,r)$.

**Proof.** Divisibility by the monic linear polynomial $X-2$ proves that
$\operatorname{NumDD}_w$ is integral. Put

```math
R_w(X):=\operatorname{Num}_w(X)
+x_w(X+1)^u-x_wX^n.
```

All coefficients below degree $n$ are nonnegative and the constant
coefficient is positive. Coefficient comparison in
$R_w=(2-X)\operatorname{Car}^{\mathbb Q}_w$ gives the positive recurrence

```math
2c_0=[X^0]R_w,
\qquad
2c_j-c_{j-1}=[X^j]R_w\quad(1\le j<n),
```

so every $c_j>0$. In (EIS-R26.3), the only fractional scalar is
$\rho(w)/D$, and `EIS-R26a` makes its coefficient at $X^{n-1}$ visible
without an additional factor. Reduction of that scalar proves
(EIS-R26b.2)--(EIS-R26b.4). $\square$

By (EIS-R1.4), $\operatorname{Cof}_D(w)$ is constant on rooted rotations and
may be written $\operatorname{Cof}_D(\mathfrak N)$ for a necklace
$\mathfrak N$.

## EIS-R27. Pair-Torsor Blindness And Jet--Core Duality

**Status: Proved for oriented distinct pairs in one full-$D$ endpoint fiber;
the degree statement has the displayed nonconstant-difference hypothesis.**

Let

```math
\rho(w^+)\equiv\rho(w^-)\pmod D,
\qquad
q:=\frac{\rho(w^+)-\rho(w^-)}D>0,
```

and define $C_\Delta\in\mathbb Z[X]$ by

```math
\Delta\operatorname{Num}-q\operatorname{Det}_{n,u}
=(2-X)C_\Delta,
\qquad
\Delta\operatorname{Num}
:=\operatorname{Num}_{w^+}-\operatorname{Num}_{w^-}.
\tag{EIS-R27.1}
```

### EIS-R27a. Difference-Torsor Blindness

```math
\boxed{
C_\Delta
=\operatorname{Car}^{\mathbb Q}_{w^+}
-\operatorname{Car}^{\mathbb Q}_{w^-}
=q\operatorname{CarKer}_{n,u}
+\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-}.}
\tag{EIS-R27a.1}
```

Thus the complete family of pair carries inside one residue fiber determines
the individual rational carries only up to a common translation. The erased
fractional coset is

```math
\frac rD\operatorname{CarKer}_{n,u}+\mathbb Z[X],
\tag{EIS-R27a.2}
```

whose vanishing is exactly $r=0$. Pair carries alone therefore cannot decide
whether the absolute carry coset is integral.

**Proof.** Subtract (EIS-R26.1) for the two words and use
$x_{w^+}-x_{w^-}=q$. Pair differences are invariant under common
translation, while (EIS-R26b.4) identifies the translated coset. $\square$

**Discussion.** This is a statement about the pair-carry data alone. If the
absolute words, residues, or one individual rational carry are separately
retained, they restore the discarded anchor.

### EIS-R27b. Exact Centered Degree

Put

```math
C_\Delta^\circ
:=C_\Delta-q\operatorname{CarKer}_{n,u}
=\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-}
=\frac{\Delta\operatorname{Num}-qD}{2-X}.
\tag{EIS-R27b.1}
```

Let

```math
d:=\min\{j\ge0:[T^j](\operatorname{Rev}_{w^+}
-\operatorname{Rev}_{w^-})\ne0\}.
```

If $d\le n-2$, then

```math
\boxed{
\deg C_\Delta^\circ
=\operatorname{span}\operatorname{supp}C_\Delta^\circ
=n-2-d,}
\tag{EIS-R27b.2}
```

and

```math
\boxed{
C_\Delta^\circ(0)
=\frac{w_0^+-w_0^--qD}{2}<0.}
\tag{EIS-R27b.3}
```

The raw pair carry has forced endpoint coefficients

```math
\boxed{
[X^{n-1}]C_\Delta=q>0,
\qquad
[X^0]C_\Delta=\frac{q+w_0^+-w_0^-}{2}\ge0.}
\tag{EIS-R27b.4}
```

Hence, when its constant coefficient is positive, a mixed-sign raw carry has
at least two coefficient sign changes.

**Proof.** `EIS-R19` gives
$\operatorname{Num}_w(X)=X^{n-1}\operatorname{Rev}_w(X^{-1})$, so
$\deg\Delta\operatorname{Num}=n-1-d$. Under $d\le n-2$, subtracting the
constant $qD$ does not change that degree; division by $2-X$ proves the
degree in (EIS-R27b.2). Equation (EIS-R27b.3) shows degree zero is occupied,
so degree equals support span. The leading term in (EIS-R27a.1) comes only
from the monic degree-$(n-1)$ row kernel. Evaluating (EIS-R27.1) at zero
proves the constant formula. $\square$

**Discussion.** Reverse-jet depth and centered-core degree are reciprocal
forms of one exact pair-difference datum. Conditional-information studies
must not count them as independent coordinates.

## EIS-R28. Positive Cyclic Carry Section And Arc Transport

**Status: Proved for every rooted word in the common positive-determinant
context; integrality statements are equivalent to full-$D$ closure.**

Put $x_0:=\rho(w)/D$ and define cyclic rational states by

```math
x_{t+1}:=\frac{3^{w_t}x_t+w_t}{2},
\qquad
x_n=x_0.
\tag{EIS-R28.1}
```

Define the positive orbit carry coefficient

```math
c_t^{\mathrm{orb}}
:=
\begin{cases}
x_{t+1},&w_t=0,\\[1mm]
x_{t+1}-x_t=(x_t+1)/2,&w_t=1.
\end{cases}
\tag{EIS-R28.2}
```

### EIS-R28a. Orbit-Resolved Carry And Ambient Current

```math
\boxed{
\operatorname{Car}^{\mathbb Q}_w(X)
=\sum_{t=0}^{n-1}
c_t^{\mathrm{orb}}X^t(X+1)^{r_t(w)}.}
\tag{EIS-R28a.1}
```

Let

```math
a_t:=t-u+r_t(w),
\qquad
b_t:=r_t(w),
\qquad
\Xi_w^{\mathrm{car}}
:=\sum_{t=0}^{n-1}c_t^{\mathrm{orb}}\mathbf e_{a_t,b_t}.
\tag{EIS-R28a.2}
```

Since $b_t\ge0$ and $u+a_t-b_t=t\ge0$, this is a positive
path-supported element of the rationalized ambient Pascal lattice, and

```math
\boxed{
\operatorname{Pas}_u(\Xi_w^{\mathrm{car}})
=\operatorname{Car}^{\mathbb Q}_w.}
\tag{EIS-R28a.3}
```

It is an integral positive ambient current exactly when $D\mid\rho(w)$.

**Proof.** The one-step identity

```math
(X+1)^{w_t}x_t+w_t-Xx_{t+1}
=(2-X)c_t^{\mathrm{orb}}
```

follows directly from (EIS-R28.1). Multiply by
$X^t(X+1)^{r_t(w)}$ and sum. Consecutive state terms telescope, leaving
$\operatorname{Num}_w-x_0\operatorname{Det}_{n,u}$, which proves
(EIS-R28a.1). Equations (EIS-R18.1) and (EIS-R28a.2) prove
(EIS-R28a.3); integrality is (EIS-R26b.3). $\square$

### EIS-R28b. Exact Rerooting Class

Let $w^{(t)}$ be the rotation beginning at time $t$, and let
$C_t:=\operatorname{Car}^{\mathbb Q}_{w^{(t)}}$. Then

```math
\boxed{
XC_{t+1}-(X+1)^{w_t}C_t
=c_t^{\mathrm{orb}}\operatorname{Det}_{n,u}.}
\tag{EIS-R28b.1}
```

In

```math
R_{n,u}^{\mathbb Q}
:=\mathbb Q[X]/(\operatorname{Det}_{n,u}),
```

both $X$ and $X+1$ are units. If
$A_t:=\sum_{j=0}^{t-1}w_j$, then

```math
\boxed{
X^t(X+1)^{-A_t}[C_t]
\text{ is independent of }t.}
\tag{EIS-R28b.2}
```

On the zero fiber this class lies in the integral quotient
$\mathbb Z[X]/(\operatorname{Det}_{n,u})$.

**Proof.** For $w=bv$, direct use of (EIS-R17.1) gives

```math
\operatorname{Num}_{0v}=X\operatorname{Num}_{v0},
```

```math
(X+1)\operatorname{Num}_{1v}
-X\operatorname{Num}_{v1}
=-\operatorname{Det}_{n,u}.
```

Combine these identities with the one-step state identity in the proof of
`EIS-R28a` to obtain (EIS-R28b.1). Reduction modulo the determinant and
iteration prove (EIS-R28b.2). $\square$

### EIS-R28c. Arc Carry Sheaf And Exact Denominator

For the cyclic arc of length $\ell\ge1$ beginning at $t$, with weight $v$,
define

```math
\operatorname{ArcCar}_w(t,\ell;X)
:=
\sum_{j=0}^{\ell-1}c_{t+j}^{\mathrm{orb}}X^j
(X+1)^{\#\{h:j<h<\ell,\ w_{t+h}=1\}}.
\tag{EIS-R28c.1}
```

Then

```math
\boxed{
X^\ell C_{t+\ell}-(X+1)^vC_t
=\operatorname{Det}_{n,u}
\operatorname{ArcCar}_w(t,\ell;X).}
\tag{EIS-R28c.2}
```

For consecutive arcs $A,B$,

```math
\boxed{
\operatorname{ArcCar}_w(AB)
=(X+1)^{u(B)}\operatorname{ArcCar}_w(A)
+X^{n(A)}\operatorname{ArcCar}_w(B).}
\tag{EIS-R28c.3}
```

Put $c:=\operatorname{Cof}_D(w)$. Every $x_t$ and
$c_t^{\mathrm{orb}}$ has reduced denominator $c$, and

```math
\boxed{
\operatorname{den}(\operatorname{ArcCar}_w(t,\ell;X))=c
\qquad(1\le\ell\le n).}
\tag{EIS-R28c.4}
```

Consequently,

```math
\boxed{
D\mid\rho(w)
\iff
\text{every nonempty cyclic arc carry is integral}.}
\tag{EIS-R28c.5}
```

**Proof.** Iterating (EIS-R28b.1) proves (EIS-R28c.2), and splitting the
sum at the arc junction proves (EIS-R28c.3). Rotation invariance
(EIS-R1.4) makes every $x_t$ have reduced denominator $c$. If $w_t=0$,
$c_t^{\mathrm{orb}}=x_{t+1}$. If $w_t=1$ and $x_t=a/c$ is reduced, then
$c_t^{\mathrm{orb}}=(a+c)/(2c)$; the recurrence makes $a+c$ even, while
every divisor common to $(a+c)/2$ and odd $c$ would divide $a$. Thus its
reduced denominator is again $c$. All arc coefficients lie in
$c^{-1}\mathbb Z$, while the constant coefficient in (EIS-R28c.1) is
$c_t^{\mathrm{orb}}$. This proves (EIS-R28c.4)--(EIS-R28c.5). $\square$

**Scope note.** The current is coordinate-correct in the extended ambient
Pascal lattice. It is not a configuration on the canonical Frobenius cells
and supplies no legal filter or containment.

## EIS-R29. Exact Ternary Genealogy And Bi-Adic Pair Budget

**Status: Proved for same-fiber words of one critical type; uncapped and
state-budget conclusions assume the displayed zero-fiber hypotheses.**

Let a length-$N$, weight-$U$ suffix $s$ have one-positions
$0\le i_1<\cdots<i_U<N$. Put

```math
\operatorname{Ter}_0(s):=0,
\qquad
\operatorname{Ter}_m(s)
:=\sum_{h=0}^{m-1}2^{i_{U-h}}3^h\pmod{3^m}
\quad(1\le m\le U),
\tag{EIS-R29.1}
```

and define

```math
\operatorname{tdepth}_U(s,t)
:=\max\{0\le m\le U:
\operatorname{Ter}_m(s)=\operatorname{Ter}_m(t)\pmod{3^m}\}.
\tag{EIS-R29.2}
```

### EIS-R29a. Capped Same-Fiber Genealogy

Suppose $w_i=p_is_i$ and $w_j=p_js_j$ lie in one full-$D$ fiber and one
critical type, where

```math
|p_i|=|p_j|=k,
\quad |p_i|_1=|p_j|_1=A,
\quad |s_i|=|s_j|=N,
\quad |s_i|_1=|s_j|_1=U.
```

For $i\ne j$ put

```math
q_{ij}:=\frac{\rho(w_i)-\rho(w_j)}D\in\mathbb Z\setminus\{0\},
```

and use $\operatorname{lcp}(p,p):=k$. Then

```math
\boxed{
\min\{\nu_3(q_{ij}),U\}
=\operatorname{tdepth}_U(s_i,s_j),}
\tag{EIS-R29a.1}
```

```math
\boxed{
\min\{\nu_2(q_{ij}),k\}
=\operatorname{lcp}(p_i,p_j).}
\tag{EIS-R29a.2}
```

If $p_i\ne p_j$, the minimum in (EIS-R29a.2) is unnecessary.

**Proof.** Only the final $m$ one-contributions to $\rho(s)$ survive modulo
$3^m$, so $\rho(s)\equiv\operatorname{Ter}_m(s)\pmod{3^m}$. The
concatenation identity and $D\equiv2^n\pmod{3^U}$ give

```math
q_{ij}\equiv2^{k-n}(\rho(s_i)-\rho(s_j))\pmod{3^U},
```

which proves (EIS-R29a.1). Modulo $2^k$ the same identity gives

```math
q_{ij}D\equiv3^U(\rho(p_i)-\rho(p_j))\pmod{2^k}.
```

Both multipliers are odd, and `EIS-R23c.1` supplies the prefix valuation when
the prefixes differ. Equality of the prefixes gives divisibility by $2^k$.
This proves (EIS-R29a.2). $\square$

### EIS-R29b. Uncapped Zero-Fiber Genealogy

Let

```math
B_{n,u}:=(\lambda_3-1)u+d_2(D),
\qquad \lambda_3:=\log_2 3.
\tag{EIS-R29b.1}
```

For distinct zero-fiber words of one critical type, $q_{ij}=x_i-x_j$ and
$p_i\ne p_j$ by `EIS-R22a`. If

```math
\lambda_3U>B_{n,u},
\tag{EIS-R29b.2}
```

then

```math
\boxed{
\nu_3(x_i-x_j)=\operatorname{tdepth}_U(s_i,s_j),
\qquad
\nu_2(x_i-x_j)=\operatorname{lcp}(p_i,p_j).}
\tag{EIS-R29b.3}
```

A row-level sufficient condition for (EIS-R29b.2) at every feasible
first-critical type is

```math
\boxed{
(2-\lambda_3)u
>(\lambda_3+2)d_2(D)+2\lambda_3.}
\tag{EIS-R29b.4}
```

Under (EIS-R29b.2), put

```math
a_{ij}:=\operatorname{lcp}(p_i,p_j),
\qquad
b_{ij}:=\operatorname{tdepth}_U(s_i,s_j).
```

Every distinct pair obeys the exact zero-specific budget

```math
\boxed{
a_{ij}+\lambda_3b_{ij}<B_{n,u}.}
\tag{EIS-R29b.5}
```

**Proof.** `EIS-R23d.1` gives $0<x_i<2^{B_{n,u}}$, hence
$|x_i-x_j|<2^{B_{n,u}}$. Under (EIS-R29b.2), a nonzero difference cannot be
divisible by $3^U$, proving the uncapped ternary identity. First crossing
gives $\sigma<u+d_2(D)+2$, while $A\le\sigma/2$, so

```math
U=u-A>\frac{u-d_2(D)-2}{2}.
```

Inequality (EIS-R29b.4) makes its ternary logarithm exceed $B_{n,u}$.
Finally $2^{a_{ij}}3^{b_{ij}}\mid x_i-x_j$ and the strict state-difference
bound prove (EIS-R29b.5). $\square$

### EIS-R29c. Joint Triple Types

For three distinct zero states, both arrays

```math
(a_{12},a_{13},a_{23}),
\qquad
(b_{12},b_{13},b_{23})
\tag{EIS-R29c.1}
```

are ultrametric valuation arrays: in each, the minimum occurs at least twice.
Each array is therefore either all tied or has one exceptional close pair.
The joint type is exactly one of:

1. tied at both primes;
2. one-sided, with an exceptional pair at exactly one prime;
3. aligned, with the same exceptional pair at both primes; or
4. transverse, with different exceptional pairs.

Every pair, including the two crossed pairs in the transverse case, must
satisfy (EIS-R29b.5).

**Proof.** For any prime $p$, the nonarchimedean inequality applied to
$(x_1-x_2)+(x_2-x_3)=x_1-x_3$ forces the minimum of the three $p$-adic
valuations to occur at least twice. The four cases enumerate whether the two
possible exceptional-pair sets are empty, equal, or distinct. $\square$

### EIS-R29d. No Ternary Bit-Suffix Or Jet Rule

For every $m\ge1$, put $L_m:=2\cdot3^{m-1}$ and

```math
s_m:=0^{L_m}1^m,
\qquad
t_m:=1^m0^{L_m}.
```

Their reverse jets differ at degree zero, but

```math
\boxed{
\rho(s_m)\equiv\rho(t_m)\pmod{3^m},
\qquad
\operatorname{tdepth}_m(s_m,t_m)=m.}
\tag{EIS-R29d.1}
```

**Proof.** The one-positions of $s_m$ are obtained from those of $t_m$ by
translation by $L_m$. Since the order of $2$ modulo $3^m$ is
$2\cdot3^{m-1}$, $2^{L_m}\equiv1\pmod{3^m}$. The terminal bits differ,
proving the reverse-jet assertion. $\square$

**Discussion.** Ternary depth is an exact arithmetic suffix code, not a
longest-common-bit-suffix statistic. A useful zero theorem must couple it to
the integral state, cyclic placement, or legality.

## EIS-R30. Signed Canonical-Frobenius Polynomial Obstruction

**Status: Proved for the signed integer lattice on the canonical positive
Frobenius cells. Positive, incidence, filter, containment, and decoding
conclusions are not claimed.**

Let

```math
\mathcal T_{u,z}
:=\{(a,b)\in\mathbb Z_{>0}^2:
a<z,\ b<u,\ au+bz<uz\}.
```

Define the restriction of the ambient Pascal map

```math
\operatorname{Pas}^{\mathrm{leg}}_{u,z}:
\mathbb Z^{\mathcal T_{u,z}}
\longrightarrow\mathbb Z[X]_{\le n-1},
\qquad
\operatorname{Pas}^{\mathrm{leg}}_{u,z}(\mathbf e_{a,b})
:=X^{u+a-b}(X+1)^b,
\tag{EIS-R30.1}
```

and put

```math
\operatorname{Span}^{\mathrm{leg}}_{u,z}
:=\operatorname{im}\operatorname{Pas}^{\mathrm{leg}}_{u,z}.
\tag{EIS-R30.2}
```

For $F\in\mathbb Z[X]_{\le n-1}$ define

```math
\operatorname{RelPoly}_{u,z}(F)
:=F+\operatorname{Span}^{\mathrm{leg}}_{u,z}.
\tag{EIS-R30.3}
```

Then

```math
\boxed{
\operatorname{RelPoly}_{u,z}(F)=0
\iff
\exists\eta\in\mathbb Z^{\mathcal T_{u,z}}:
\operatorname{Pas}^{\mathrm{leg}}_{u,z}(\eta)=F.}
\tag{EIS-R30.4}
```

This membership is decidable by the Hermite or Smith normal form of the
integer coefficient matrix in (EIS-R30.1). Moreover,

```math
\boxed{
\operatorname{Pas}^{\mathrm{leg}}_{u,z}(\eta)(2)=24S_+(\eta),}
\tag{EIS-R30.5}
```

so a source intended to realize mass $mD$ must satisfy $F(2)=24mD$.

**Proof.** Equation (EIS-R30.4) is the kernel criterion for the quotient by
the displayed integer image. Equation (EIS-R30.5) is the canonical cell
weight identity (EIS-R18.4). Integer-lattice membership is exactly the
standard HNF/SNF problem for the finite coefficient matrix. $\square$

### EIS-R30a. Rootwise Polynomial Transport

For $w=bv$,

```math
\boxed{
\operatorname{Num}_{0v}=X\operatorname{Num}_{v0},}
\tag{EIS-R30a.1}
```

```math
\boxed{
(X+1)\operatorname{Num}_{1v}
-X\operatorname{Num}_{v1}
=-\operatorname{Det}_{n,u}.}
\tag{EIS-R30a.2}
```

Thus every rooted source may be transported in its exact polynomial chart
before applying (EIS-R30.3), with no reflected Frobenius-cell identification.

**Proof.** Expand (EIS-R17.1) after moving the initial bit to the end. For an
initial zero every occupied exponent increases by one. For an initial one,
the leading contribution is $(X+1)^{u-1}$ and direct cancellation leaves
$(X+1)^u-X^n=-\operatorname{Det}_{n,u}$. $\square$

### EIS-R30b. One-Sided Hierarchy Barrier

For a fixed source polynomial, the feasible source classes satisfy

```math
\boxed{
\text{signed integer realization}
\supseteq
\text{nonnegative integer realization}
\supseteq
\text{$0/1$ cell realization}
\supseteq
\text{ideal/filter incidence realization}
\supseteq
\text{neutral contained filter with decoded child}.}
\tag{EIS-R30b.1}
```

A nonzero class in (EIS-R30.3) obstructs every stronger layer. A zero class
opens only the nonnegative integer layer. No abelian quotient can have
vanishing exactly on the nonempty upper-filter incidence vectors, because
that set is not a subgroup: it is not closed under negation or subtraction.

**Scope note.** `EIS-R30` types the signed rectification gate. It neither
produces a positive legal object nor enters the hypotheses of `RWZ-R30`.

## EIS-R31. Exact Legal Pascal Span And Free Relative Quotient

**Status: Proved in the common result context with $z>1$.**

Put, theorem-locally,

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor.
\tag{EIS-R31.1}
```

Then the signed legal image of `EIS-R30` is exactly

```math
\boxed{
\operatorname{Span}^{\mathrm{leg}}_{u,z}
=X^{k_{\mathrm{leg}}}(X+1)
\mathbb Z[X]_{\le n-k_{\mathrm{leg}}-2}.}
\tag{EIS-R31.2}
```

Consequently, for $F(X)=\sum_{j=0}^{n-1}c_jX^j$,

```math
\boxed{
\operatorname{RelPoly}_{u,z}(F)=0
\iff
c_0=\cdots=c_{k_{\mathrm{leg}}-1}=0
\ \land\ F(-1)=0.}
\tag{EIS-R31.3}
```

The image is saturated, with

```math
\boxed{
\operatorname{rank}_{\mathbb Z}
\operatorname{Span}^{\mathrm{leg}}_{u,z}
=n-k_{\mathrm{leg}}-1,
\qquad
\mathbb Z[X]_{\le n-1}/
\operatorname{Span}^{\mathrm{leg}}_{u,z}
\cong\mathbb Z^{k_{\mathrm{leg}}+1}.}
\tag{EIS-R31.4}
```

**Proof.** Write

```math
P_{a,b}:=X^{u+a-b}(X+1)^b
\qquad((a,b)\in\mathcal T_{u,z}).
```

Since $1\le a<z$ and $\gcd(u,z)=1$, write
$au=q_az+s_a$ with $1\le s_a<z$. The integral cell inequality gives

```math
au+bz\le uz-1
\Longrightarrow
b\le u-\left\lceil\frac{au+1}{z}\right\rceil
=u-\left\lfloor\frac{au}{z}\right\rfloor-1.
```

Therefore

```math
u+a-b
\ge a+\left\lfloor\frac{au}{z}\right\rfloor+1
\ge2+\left\lfloor\frac uz\right\rfloor
=k_{\mathrm{leg}}.
```

Every $b$ is positive and $\deg P_{a,b}=u+a\le n-1$, proving the inclusion
from left to right in (EIS-R31.2).

For the reverse inclusion, put $Q_j:=X^j(X+1)$. If
$u\le j\le n-2$, then $(a,b)=(j-u+1,1)$ is legal because

```math
1\le a\le z-1,
\qquad
au+z\le(z-1)u+z<uz,
```

and $P_{a,1}=Q_j$. If $k_{\mathrm{leg}}\le j\le u-1$, put
$a=1$ and $b=u+1-j$. The lower bound on $j$ gives

```math
2\le b\le u-\left\lfloor\frac uz\right\rfloor-1,
```

which is exactly the legal range for $(1,b)$. Moreover,

```math
P_{1,b}
=Q_j(X+1)^{b-1}
=Q_j+\sum_{h=1}^{b-1}\binom{b-1}{h}Q_{j+h}.
\tag{EIS-R31.5}
```

Descending induction on $j$, starting from the already obtained
$Q_u,\ldots,Q_{n-2}$, now gives every
$Q_j$ with $k_{\mathrm{leg}}\le j\le n-2$. These $Q_j$ form a basis of the
right side of (EIS-R31.2), proving equality.

Divisibility by $X^{k_{\mathrm{leg}}}$ is equivalent to the displayed low-
coefficient vanishings, and the remaining factor is divisible by $X+1$ iff
$F(-1)=0$. This proves (EIS-R31.3). Finally, the homomorphism

```math
F\longmapsto(c_0,\ldots,c_{k_{\mathrm{leg}}-1},F(-1))
\in\mathbb Z^{k_{\mathrm{leg}}+1}
```

is surjective and has kernel (EIS-R31.2), proving saturation, rank, and
(EIS-R31.4). $\square$

**Discussion.** The signed obstruction has no torsion and requires no
rowwise HNF/SNF calculation. Equations (EIS-R31.2)--(EIS-R31.3) do not
produce a nonnegative, $0/1$, ideal/filter, neutral, contained, or decoded
realization.

## EIS-R32. Universal Signed Obstruction For The Raw Cyclic Carry

**Status: Proved in the common result context with $z>1$.**

For every rooted word $w$, put

```math
\widehat{\operatorname{Car}}_w
:=\operatorname{Cof}_D(w)\operatorname{Car}^{\mathbb Q}_w
\in\mathbb Z_{>0}[X].
\tag{EIS-R32.1}
```

Then

```math
\boxed{
\operatorname{RelPoly}_{u,z}
(\widehat{\operatorname{Car}}_w)\ne0.}
\tag{EIS-R32.2}
```

In particular, on the full-$D$ zero fiber,

```math
\boxed{
D\mid\rho(w)
\Longrightarrow
\operatorname{RelPoly}_{u,z}
(\operatorname{Car}_w)\ne0.}
\tag{EIS-R32.3}
```

**Proof.** `EIS-R26b` gives (EIS-R32.1), degree at most $n-1$, and strict
positivity of every coefficient. Hence

```math
[X^0]\widehat{\operatorname{Car}}_w>0.
```

But `EIS-R31.3` requires the constant coefficient of every member of
$\operatorname{Span}^{\mathrm{leg}}_{u,z}$ to vanish. This proves
(EIS-R32.2); on the zero fiber
$\operatorname{Cof}_D(w)=1$, giving (EIS-R32.3). $\square$

**Discussion.** This excludes direct signed realization of the raw positive
cyclic carry on the canonical legal Frobenius cells. It does not exclude a
different source obtained by a proved boundary, subtraction, relative
normalization, or other transformation; such an operation must specify its
root chart, integrality, rerooting law, and legal meaning independently.

## EIS-R33. Canonical Signed Legal Projection

**Status: Proved in the common result context with $z>1$.**

Let $k:=2+\lfloor u/z\rfloor=k_{\mathrm{leg}}$ as in `EIS-R31`. For
$F\in\mathbb Z[X]_{\le n-1}$, define

```math
\operatorname{Low}_{<k}(F)
:=\sum_{j=0}^{k-1}[X^j]F\,X^j,
\qquad
F_{\ge k}:=F-\operatorname{Low}_{<k}(F),
\tag{EIS-R33.1}
```

and

```math
\boxed{
\operatorname{Proj}^{\mathrm{leg}}_{u,z}(F)
:=F_{\ge k}-(-1)^kF_{\ge k}(-1)X^k.}
\tag{EIS-R33.2}
```

Then

```math
\boxed{
\operatorname{Proj}^{\mathrm{leg}}_{u,z}(F)
\in\operatorname{Span}^{\mathrm{leg}}_{u,z},
\qquad
F-\operatorname{Proj}^{\mathrm{leg}}_{u,z}(F)
=\operatorname{Low}_{<k}(F)+(-1)^kF_{\ge k}(-1)X^k.}
\tag{EIS-R33.3}
```

Moreover,

```math
\boxed{
\mathbb Z[X]_{\le n-1}
=\operatorname{Span}^{\mathrm{leg}}_{u,z}
\oplus
\left(
\mathbb Z[X]_{<k}\oplus\mathbb ZX^k
\right),}
\tag{EIS-R33.4}
```

and $\operatorname{Proj}^{\mathrm{leg}}_{u,z}$ is the associated
$\mathbb Z$-linear idempotent projection.

**Proof.** The polynomial in (EIS-R33.2) has no terms below degree $k$, and
its value at $-1$ is zero. `EIS-R31.3` therefore puts it in the signed legal
span. Subtraction gives (EIS-R33.3). If $F$ is already in that span, then
$F_{\ge k}=F$ and $F(-1)=0$, so the map fixes $F$. Its residual lies in the
displayed rank-$(k+1)$ complement, which intersects the legal span trivially
by `EIS-R31.3`; this proves (EIS-R33.4) and idempotence. $\square$

**Discussion.** The projection solves only the signed linear rectification
problem. It does not produce nonnegative coefficients, $0/1$ incidence, an
ideal or filter, containment, neutrality, decoding, or rerooting-compatible
legal data. The $F(-1)$ coordinate records cancellation present in a whole
Pascal character and generally lost after splitting it into interval
summands.

## EIS-R34. Covariant Rooted-Ball Arc Kernel

**Status: Proved for every rooted word in the common result context.**

For $R\in\mathbb Z_{\ge0}$ with $R\le(D-1)/2$, put

```math
\operatorname{Ball}_D(R)
:=\{y\in\mathbb Z/D\mathbb Z:
|\operatorname{cent}_D(y)|\le R\}.
\tag{EIS-R34.1}
```

Here $\operatorname{cent}_D(y)$ is the unique integer representative of
$y$ in $(-D/2,D/2]$.

For the length-$j$ prefix $w[0:j]$, define

```math
\operatorname{RotMul}_j(w)
:=3^{|w[0:j]|_1}2^{-j}
\in(\mathbb Z/D\mathbb Z)^\times.
\tag{EIS-R34.2}
```

Then `EIS-R1.2` gives
$\rho_j(w)\equiv\operatorname{RotMul}_j(w)\rho_0(w)\pmod D$. Define

```math
\operatorname{HitKer}_{w,R}(y)
:=\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
(\operatorname{RotMul}_j(w)y).
\tag{EIS-R34.3}
```

### EIS-R34a. Covariant Centering

For a target $\zeta\in\mathbb Z/D\mathbb Z$,

```math
\boxed{
\sum_{j=0}^{n-1}
\mathbf1_{\operatorname{Ball}_D(R)}
\left(
\rho_j(w)-\operatorname{RotMul}_j(w)\zeta
\right)
=\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta).}
\tag{EIS-R34a.1}
```

In the base-root coordinate, fixed and covariant targets respectively have
centers

```math
\operatorname{RotMul}_j(w)^{-1}\zeta,
\qquad
\zeta.
\tag{EIS-R34a.2}
```

**Proof.** Factor $\operatorname{RotMul}_j(w)$ from the covariant
difference. Pulling the ball back by this unit gives the two centers in
(EIS-R34a.2). $\square$

### EIS-R34b. Exact Arc Overlap And No-Wrap Law

For roots $j,k$, let the oriented cyclic arc from $j$ to $k$ have length
$\ell$ and contain $v$ one-bits. Define

```math
\operatorname{ArcOv}_{\ell,v}(R)
:=\left|
\operatorname{Ball}_D(R)
\cap
(3^v2^{-\ell})^{-1}\operatorname{Ball}_D(R)
\right|.
\tag{EIS-R34b.1}
```

**Bound Result.** Equivalently,

```math
\boxed{
\operatorname{ArcOv}_{\ell,v}(R)
=\#\{(x,y)\in[-R,R]^2:
3^vx\equiv2^\ell y\pmod D\}.}
\tag{EIS-R34b.2}
```

If

```math
(3^v+2^\ell)R<D,
\tag{EIS-R34b.3}
```

then

```math
\boxed{
\operatorname{ArcOv}_{\ell,v}(R)
=2\left\lfloor
\frac{R}{\max(2^\ell,3^v)}
\right\rfloor+1.}
\tag{EIS-R34b.4}
```

In particular,

```math
\operatorname{ArcOv}_{1,0}(R)=2\left\lfloor\frac R2\right\rfloor+1
\quad(3R<D),
\qquad
\operatorname{ArcOv}_{1,1}(R)=2\left\lfloor\frac R3\right\rfloor+1
\quad(5R<D).
\tag{EIS-R34b.5}
```

**Proof.** The multiplier ratio is
$\operatorname{RotMul}_k\operatorname{RotMul}_j^{-1}=3^v2^{-\ell}$,
which proves (EIS-R34b.2). Under (EIS-R34b.3), the absolute value of
$3^vx-2^\ell y$ is less than $D$, so the congruence is equality. Coprimality
gives $x=2^\ell t$, $y=3^vt$; counting the allowed integers $t$ proves
(EIS-R34b.4)--(EIS-R34b.5). $\square$

### EIS-R34c. Exact Target-Average Pair Count

For each $j<k$, let $(\ell_{jk},v_{jk})$ be its intrinsic cyclic arc type.
Then

```math
\boxed{
\frac1D\sum_{\zeta\bmod D}
\binom{\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta)}2
=\frac1D\sum_{0\le j<k<n}
\operatorname{ArcOv}_{\ell_{jk},v_{jk}}(R).}
\tag{EIS-R34c.1}
```

**Proof.** Expand the binomial coefficient into pair indicators. As
$\zeta$ varies, $\rho_0(w)-\zeta$ runs through every residue once; each pair
sum is its arc-overlap cardinality from (EIS-R34b.1). $\square$

### EIS-R34d. Centered Self-Incidence Residuals

Define

```math
\operatorname{RootNbr}_w(R)
:=\bigcup_{j=0}^{n-1}
\operatorname{RotMul}_j(w)^{-1}\operatorname{Ball}_D(R).
\tag{EIS-R34d.1}
```

The target-centered residuals

```math
\begin{aligned}
\operatorname{SelfRes}_{w,\zeta}(R)
&:=\mathbf1_{\{\rho_0(w)-\zeta\in\operatorname{RootNbr}_w(R)\}}
-\frac{|\operatorname{RootNbr}_w(R)|}{D},\\
\operatorname{PairRes}_{w,\zeta}(R)
&:=\binom{\operatorname{HitKer}_{w,R}(\rho_0(w)-\zeta)}2
-\frac1D\sum_{j<k}
\operatorname{ArcOv}_{\ell_{jk},v_{jk}}(R)
\end{aligned}
\tag{EIS-R34d.2}
```

satisfy

```math
\boxed{
\sum_{\zeta\bmod D}\operatorname{SelfRes}_{w,\zeta}(R)=0,
\qquad
\sum_{\zeta\bmod D}\operatorname{PairRes}_{w,\zeta}(R)=0.}
\tag{EIS-R34d.3}
```

**Proof.** Translation by $\rho_0(w)$ makes the first indicator visit every
element of $\operatorname{RootNbr}_w(R)$ once. The second identity is
(EIS-R34c.1). $\square$

**Discussion.** Raw covariant pair overlap is determined in target average
by the cyclic arc census. Any target-specific small-ball claim must therefore
use a centered residual such as (EIS-R34d.2), and pointwise behavior may still
depend on wrapped equations
$3^vx-2^\ell y=mD$ with $m\in\mathbb Z\setminus\{0\}$. The theorem does
not assert that zero has a nonzero residual or that arc conditioning excludes
it.

## EIS-R35. Coherent-Wrap Criterion And Translation-Blind Descent Firewall

### EIS-R35a. Comparable Endpoint-Difference Avoidance

**Status: Proved in the common result context.**

For $J\subsetneq I$ in $\mathcal J_{u,z}$, put $F:=I\setminus J$. Then $F$
is a nonempty upper filter of $I$, and

```math
\boxed{
E_D(I)=E_D(J)
\iff
D\mid S_+(F)
\iff
S_+(F)=mD
\text{ for a unique }m\in\mathbb Z_{>0}.}
\tag{EIS-R35a.1}
```

Consequently every full-$D$ endpoint fiber is an antichain exactly when

```math
\boxed{
\forall J,I\in\mathcal J_{u,z},\quad
J\subsetneq I
\Longrightarrow
D\nmid S_+(I\setminus J).}
\tag{EIS-R35a.2}
```

If the child is required to be nonempty, the same equivalence restricts
(EIS-R35a.2) to nonempty proper upper filters $F\subsetneq I$ whose
complements remain legal ideals.

**Proof.** Ideality makes $I\setminus J$ an upper filter of $I$. By
`EIS-R6.4`, endpoint equality is equivalent to
$S_+(I)\equiv S_+(J)\pmod D$, hence to $D\mid S_+(F)$. Every cell mass is a
positive integer by `EIS-R6.1`, so $S_+(F)>0$ and the quotient $m$ is a
positive integer. It is unique. Quantifying over all comparable distinct
pairs proves (EIS-R35a.2), and the complement correspondence gives the final
restriction. $\square$

**Discussion.** In the `EIS-R2` component assignment, comparability means
that every connected skew component lies on the same side; it does not mean
that the skew difference is connected. Thus the relevant distinction is a
coherent positive component sum, not a one-component circuit.

### EIS-R35b. Translation-Blind Neutral-Descent Nonidentifiability

**Status: Proved for every finite poset, every integer $M>1$, and every map
into $\mathbb Z/M\mathbb Z$; this subresult overrides the common positive-row
context.**

Let $P$ be a finite poset, let
$f:\mathcal J(P)\to\mathbb Z/M\mathbb Z$, and define

```math
\operatorname{NDesc}_f(r)
:=
\mathbf1_{\{\exists\,\varnothing\ne J\subsetneq I: f(J)=f(I)=r\}}
\in\{0,1\}.
\tag{EIS-R35b.1}
```

For $c\in\mathbb Z/M\mathbb Z$, put $f_c(I):=f(I)+c$. Then

```math
\boxed{
\operatorname{NDesc}_{f_c}(r)
=
\operatorname{NDesc}_f(r-c).}
\tag{EIS-R35b.2}
```

Let $\mathcal T$ be any carrier on such endpoint maps satisfying

```math
\mathcal T(f_c)=\mathcal T(f)
\qquad
(c\in\mathbb Z/M\mathbb Z).
\tag{EIS-R35b.3}
```

If

```math
\exists r,s\in\mathbb Z/M\mathbb Z:
\operatorname{NDesc}_f(r)\ne\operatorname{NDesc}_f(s),
\tag{EIS-R35b.4}
```

then no function $\Phi$ of $\mathcal T$ determines zero-target neutral
descent on every translate:

```math
\boxed{
\nexists\Phi:\quad
\operatorname{NDesc}_{f_c}(0)
=
\Phi\!\left(\mathcal T(f_c)\right)
\quad
\text{for every }c\in\mathbb Z/M\mathbb Z.}
\tag{EIS-R35b.5}
```

**Proof.** The equalities $f_c(I)=f_c(J)=r$ are equivalent to
$f(I)=f(J)=r-c$, proving (EIS-R35b.2). Choose $r,s$ as in
(EIS-R35b.4). Translation by $-r$ and by $-s$ gives

```math
\operatorname{NDesc}_{f_{-r}}(0)
=\operatorname{NDesc}_f(r)
\ne
\operatorname{NDesc}_f(s)
=\operatorname{NDesc}_{f_{-s}}(0),
```

whereas (EIS-R35b.3) gives
$\mathcal T(f_{-r})=\mathcal T(f)=\mathcal T(f_{-s})$. A function of the
carrier cannot take two values on the same input, proving (EIS-R35b.5).
$\square$

**Discussion.** The theorem applies to the full endpoint-difference
enumerator, all collision moments, unanchored fiber sizes, signed
skew-component circuits, and any containment-decorated composition of these,
as long as the construction remains invariant under $f\mapsto f+c$. It does
not apply after an absolute target anchor has been restored. It is a
nonidentifiability theorem for a specified analytic method class, not a
runtime lower bound, undecidability statement, or proof that an anchored
carrier must be large.

**Compute Support.** `CTF-E15`--`CTF-E22` certify on $(n,u,z)=(27,17,10)$
nonzero endpoint fibers containing nonempty proper comparable pairs. On this
row $N_{u,z}=312{,}455<D=5{,}077{,}565$, so the same full-$D$ endpoint map
also has empty, hence descent-free, fibers. Thus (EIS-R35b.4) is nonvacuous
on a canonical legal IA endpoint map. The certified finite domain and
artifacts are recorded in
[`cap-tower-first-return-emp-results.md`](../../../descent-completion/cap-tower-first-return/results/cap-tower-first-return-emp-results.md)
and its linked operational summaries.

### EIS-R35c. Gauge Completeness Of Labeled Cover Differences

**Status: Proved for every connected finite graph and every map into an
abelian group; the endpoint specialization is proved in the common result
context.**

Let $G=(A,\mathcal E)$ be a nonempty connected finite graph, choose an
orientation of each edge, and let $f:A\to H$ for an abelian group $H$. Put

```math
\operatorname{EdgeDiff}_G(f)
:=
\bigl(f(v)-f(u)\bigr)_{(u,v)\in\mathcal E}.
\tag{EIS-R35c.1}
```

For $f,g:A\to H$,

```math
\boxed{
\operatorname{EdgeDiff}_G(f)=\operatorname{EdgeDiff}_G(g)
\iff
\exists!c\in H:\ g(a)=f(a)+c
\quad(a\in A).}
\tag{EIS-R35c.2}
```

Consequently, for any base vertex $a_0$, the data

```math
\boxed{
\left(f(a_0),\operatorname{EdgeDiff}_G(f)\right)
\text{ determine }f\text{ uniquely}.}
\tag{EIS-R35c.3}
```

The undirected Hasse graph of $\mathcal J_{u,z}$ is connected. Since
$E_D(\varnothing)=1$, the full labeled cover-difference field has the exact
anchored reconstruction

```math
\boxed{
E_D(I)
=
1+
\sum_{e\in\pi_{\varnothing,I}}
\operatorname{EdgeDiff}_{\operatorname{Hasse}(\mathcal J_{u,z})}(E_D)_e
\quad\text{in }\mathbb Z/D\mathbb Z,}
\tag{EIS-R35c.4}
```

where every edge of a path $\pi_{\varnothing,I}$ is read with its traversal
sign. The value is independent of the chosen path.

**Proof.** If $g=f+c$, all edge differences agree. Conversely put
$h:=g-f$. Equality of the edge fields gives $h(v)=h(u)$ on every edge.
Connectedness makes $h$ constant on $A$, and its value at any vertex is the
unique $c$, proving (EIS-R35c.2). Summing oriented edge differences along a
path from $a_0$ proves (EIS-R35c.3).

For any nonempty ideal, repeated deletion of a maximal element gives a Hasse
path to the empty ideal, so the ideal-lattice Hasse graph is connected.
Equation (EIS-C.5) gives $E_D(\varnothing)=1$; applying (EIS-R35c.3) proves
(EIS-R35c.4), including path independence. $\square$

**Discussion.** Results `EIS-R35b`--`EIS-R35c` make the boundary sharp. The
complete unanchored labeled difference field loses exactly one global
additive phase; the canonical empty-ideal anchor restores it. But the
restored field then reproduces the entire endpoint map on the labeled legal
domain. This proves neither that a smaller anchored carrier is impossible nor
that endpoint reconstruction is computationally hard. It identifies the
remaining question exactly: whether a target-sensitive carrier strictly
weaker than the full anchored endpoint map can exclude the zero fiber or its
coherent wraps.

### EIS-R35d. Exact Translation-Period Firewall

**Status: Proved for every finite abelian target group and every finite-poset
endpoint map; the full-$D$ specialization is proved in the common result
context.**

Let $G$ be a finite abelian group, let $P$ be a finite poset, let
$f:\mathcal J(P)\to G$, and define

```math
d_f(r)
:=
\mathbf1_{\{\exists\,\varnothing\ne J\subsetneq I:f(J)=f(I)=r\}},
\qquad
\Delta_f:=\{r\in G:d_f(r)=1\}.
\tag{EIS-R35d.1}
```

The translation-period set

```math
\boxed{
\operatorname{Per}(d_f)
:=
\{h\in G:d_f(r+h)=d_f(r)\text{ for every }r\in G\}}
\tag{EIS-R35d.2}
```

is a subgroup of $G$. Let $H\le G$, and suppose a carrier $\mathcal T$ on
the translation orbit $f_c:=f+c$ satisfies

```math
\mathcal T(f_{c+h})=\mathcal T(f_c)
\qquad(c\in G,\ h\in H).
\tag{EIS-R35d.3}
```

If zero-target neutral descent is determined by that carrier on every
translate, then

```math
\boxed{
\left[
\exists\Phi:\ d_{f_c}(0)=\Phi(\mathcal T(f_c))
\text{ for every }c\in G
\right]
\Longrightarrow
H\le\operatorname{Per}(d_f).}
\tag{EIS-R35d.4}
```

Conversely, $c+\operatorname{Per}(d_f)$ determines $d_{f_c}(0)$. Hence
$G/\operatorname{Per}(d_f)$ is the coarsest group-quotient phase label that
can determine zero descent throughout the translation orbit.

**Bound Result.** Since $\Delta_f$ is a union of
$\operatorname{Per}(d_f)$-cosets,

```math
\boxed{
\gcd(|\Delta_f|,|G|)=1
\Longrightarrow
\operatorname{Per}(d_f)=\{0\}.}
\tag{EIS-R35d.5}
```

Under (EIS-R35d.5), every homomorphic phase carrier
$q:G\to Q$ that determines zero descent on all translates is injective:

```math
\boxed{
d_{f_c}(0)=\Psi(q(c))\ \forall c
\Longrightarrow
\ker q=\{0\},
\qquad |Q|\ge|G|.}
\tag{EIS-R35d.6}
```

**Proof.** The identity element lies in $\operatorname{Per}(d_f)$;
periods are closed under addition and inverses, so (EIS-R35d.2) is a
subgroup. By `EIS-R35b.2`,

```math
d_{f_c}(0)=d_f(-c).
\tag{EIS-R35d.7}
```

For $h\in H$, (EIS-R35d.3) and the assumed decoder give
$d_f(-c-h)=d_f(-c)$ for every $c$, hence $h\in\operatorname{Per}(d_f)$.
This proves (EIS-R35d.4). Conversely, if $c-c'$ is a period, then
$d_f(-c)=d_f(-c')$, so the quotient label is sufficient.

Translation by $\operatorname{Per}(d_f)$ preserves $\Delta_f$, making it a
disjoint union of cosets. Thus $|\operatorname{Per}(d_f)|$ divides both
$|\Delta_f|$ and $|G|$; coprimality proves (EIS-R35d.5). Finally apply
(EIS-R35d.4) to $H=\ker q$. A trivial kernel makes $q$ injective and proves
(EIS-R35d.6). $\square$

**Compute Support.** In the complete `CTF-E15` pair catalog on
$(n,u,z)=(27,17,10)$, the $1{,}301$ comparable pairs occupy exactly
$1{,}298$ distinct full-$D$ endpoint residues. The catalog has SHA-256
`ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e`:
[`ctf_closure_atoms_e1_v2_20260730_pairs.csv`](../../../../../../working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv).
Since

```math
D=5{,}077{,}565,
\qquad
\gcd(1{,}298,D)=1,
\tag{EIS-R35d.8}
```

the certified descent indicator on this canonical legal endpoint map has
trivial translation-period subgroup. Consequently every proper-modulus or
partial-CRT homomorphic phase quotient fails on its translation orbit; a
sufficient group-quotient phase label needs at least $D$ labels, hence at
least $23$ binary bits. This finite support does not assert that a translated
map is itself the canonical endpoint normalization.

**Discussion.** The result closes every residual *subgroup* phase ambiguity,
not arbitrary compression. A nonhomomorphic carrier could partition
translations by the descent bit itself, so no unconditional state-size,
runtime, or information lower bound follows. The remaining anchored-carrier
question must therefore impose structural computability, locality,
functoriality, or another non-tautological carrier class.

### EIS-R35e. Zero-Control Interface For Neutral Descent

**Status: Proved for every finite poset and every endpoint map into a finite
set with a distinguished zero; the full-$D$ specialization is proved in the
common result context.**

Let $P$ be a finite poset, let $f:\mathcal J(P)\to G$ with $0\in G$, and put

```math
\operatorname{Hit}_f(0)
:=\#\{I\in\mathcal J(P):f(I)=0\},
\qquad
\operatorname{NDesc}_f(0)
:=\mathbf1_{\{\exists\,\varnothing\ne J\subsetneq I:
f(J)=f(I)=0\}}.
\tag{EIS-R35e.1}
```

Neutral descent always requires at least two zero ideals:

```math
\boxed{
\operatorname{NDesc}_f(0)=1
\Longrightarrow
\operatorname{Hit}_f(0)\ge2.}
\tag{EIS-R35e.2}
```

Define the zero-to-descent bridge

```math
\operatorname{ZDB}(f)
:\Longleftrightarrow
\left[
\operatorname{Hit}_f(0)>0
\Longrightarrow
\operatorname{NDesc}_f(0)=1
\right].
\tag{EIS-R35e.3}
```

Then a neutral-descent exclusion controls the zero fiber exactly through this
additional bridge:

```math
\boxed{
\operatorname{ZDB}(f)
\ \wedge\
\operatorname{NDesc}_f(0)=0
\Longrightarrow
\operatorname{Hit}_f(0)=0.}
\tag{EIS-R35e.4}
```

The stronger well-founded descent condition is equivalent to zero-fiber
emptiness:

```math
\boxed{
\operatorname{Hit}_f(0)=0
\iff
\forall I\in\mathcal J(P),\quad
f(I)=0
\Longrightarrow
\exists J\subsetneq I:\ f(J)=0.}
\tag{EIS-R35e.5}
```

For the canonical full-$D$ endpoint, $E_D(\varnothing)=1$, so every $J$ in
(EIS-R35e.5) is automatically nonempty. Moreover

```math
\operatorname{Hit}_f(0)=\operatorname{Hit}_{u,z}(D),
\qquad
\operatorname{NDesc}_f(0)=d_{E_D}(0).
\tag{EIS-R35e.6}
```

**Proof.** A witness to $\operatorname{NDesc}_f(0)=1$ consists of distinct
zero ideals $J\subsetneq I$, proving (EIS-R35e.2). Statement (EIS-R35e.4) is
the contrapositive of (EIS-R35e.3) after imposing
$\operatorname{NDesc}_f(0)=0$.

If the zero fiber is empty, the right side of (EIS-R35e.5) is vacuous.
Conversely, if the zero fiber is nonempty, finiteness supplies an
inclusion-minimal zero ideal $I_0$. It has no proper zero subideal, so the
right side fails. This proves (EIS-R35e.5). Equation (EIS-C.5) gives
$E_D(\varnothing)=1$, and the definitions give (EIS-R35e.6). $\square$

**Discussion.** Collision, component, defect, and coherent-wrap
classifications constrain $\operatorname{NDesc}_f(0)$ only after the
absolute zero label is known. They do not prove $\operatorname{ZDB}(f)$.
In the canonical cycle setting, `RWZ-R24` proves that one zero necklace and
all its rotations give only one canonical legal zero ideal; a second
independently rooted and comparable zero ideal is not forced. Thus an isolated
zero remains compatible with every established neutral-descent theorem.

### EIS-R35f. Exact Occupancy-Period Firewall

**Status: Proved for every finite abelian target group and every finite-domain
endpoint map; the full-$D$ specialization is proved in the common result
context.**

Let $A$ be a finite nonempty set, let $G$ be a finite abelian group, and let
$f:A\to G$. Define

```math
\operatorname{Occ}_f(r)
:=\mathbf1_{\{\exists a\in A:f(a)=r\}},
\qquad
\operatorname{Per}(\operatorname{Occ}_f)
:=\{h\in G:\operatorname{Occ}_f(r+h)=\operatorname{Occ}_f(r)
\ \forall r\in G\}.
\tag{EIS-R35f.1}
```

Then $\operatorname{Per}(\operatorname{Occ}_f)\le G$. Let $H\le G$, put
$f_c:=f+c$, and suppose a carrier $\mathcal T$ satisfies

```math
\mathcal T(f_{c+h})=\mathcal T(f_c)
\qquad(c\in G,\ h\in H).
\tag{EIS-R35f.2}
```

If zero occupancy is determined by $\mathcal T$ on every translate, then

```math
\boxed{
\left[
\exists\Phi:\ \operatorname{Occ}_{f_c}(0)
=\Phi(\mathcal T(f_c))\ \forall c\in G
\right]
\Longrightarrow
H\le\operatorname{Per}(\operatorname{Occ}_f).}
\tag{EIS-R35f.3}
```

Conversely, $c+\operatorname{Per}(\operatorname{Occ}_f)$ determines
$\operatorname{Occ}_{f_c}(0)$. Hence
$G/\operatorname{Per}(\operatorname{Occ}_f)$ is the coarsest group-quotient
phase label that determines zero occupancy throughout the translation orbit.

**Bound Result.** Since $f(A)$ is a union of
$\operatorname{Per}(\operatorname{Occ}_f)$-cosets,

```math
\boxed{
\gcd(|f(A)|,|G|)=1
\Longrightarrow
\operatorname{Per}(\operatorname{Occ}_f)=\{0\}.}
\tag{EIS-R35f.4}
```

Under (EIS-R35f.4), every homomorphic phase carrier $q:G\to Q$ that
determines zero occupancy on every translate is injective:

```math
\boxed{
\operatorname{Occ}_{f_c}(0)=\Psi(q(c))\ \forall c
\Longrightarrow
\ker q=\{0\},
\qquad |Q|\ge|G|.}
\tag{EIS-R35f.5}
```

**Proof.** Translation gives
$\operatorname{Occ}_{f_c}(0)=\operatorname{Occ}_f(-c)$. If $h\in H$,
(EIS-R35f.2) and the assumed decoder imply
$\operatorname{Occ}_f(-c-h)=\operatorname{Occ}_f(-c)$ for every $c$, hence
$h\in\operatorname{Per}(\operatorname{Occ}_f)$ and (EIS-R35f.3) follows.
The converse is immediate from the definition of the period subgroup.

Translation by the period subgroup preserves $f(A)$, so $f(A)$ is a disjoint
union of its cosets. Therefore
$|\operatorname{Per}(\operatorname{Occ}_f)|$ divides both $|f(A)|$ and
$|G|$, proving (EIS-R35f.4). Apply (EIS-R35f.3) with $H=\ker q$ to prove
(EIS-R35f.5). $\square$

**Compute Support.** On the complete $(n,u,z)=(27,17,10)$ canonical legal
map, $N_{u,z}=312{,}455$. The pinned complete pair catalog has $5{,}067$
fibers of size two and $25$ of size three, hence collision excess $5{,}117$
and

```math
|E_D(\mathcal J_{17,10})|
=312{,}455-5{,}117
=307{,}338,
\qquad
\gcd(307{,}338,5{,}077{,}565)=1.
\tag{EIS-R35f.6}
```

The catalog SHA-256 is
`ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e`:
[`ctf_closure_atoms_e1_v2_20260730_pairs.csv`](../../../../../../working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv).
Thus the occupancy-period subgroup is trivial on this translation orbit, and
every sufficient group-quotient occupancy phase label needs all $D$ classes,
hence at least $23$ binary bits. This is an identifiability control; a
translated map is not thereby a canonical Collatz endpoint normalization.

**Discussion.** This closes proper subgroup, proper-modulus, and partial-CRT
phase carriers for zero occupancy on the certified orbit. It does not exclude
the canonical zero fiber or bound arbitrary nonhomomorphic carriers. In
particular, the one-bit carrier that directly stores occupancy is sufficient
but tautological; a broader intractability theorem must impose an independent
structural carrier class.

## EIS-R36. Exact Low-Length Multiplicity And Comparability Onsets

**Status: Proved by exhaustive exact certificates on every canonical legal
ideal of every coprime positive row through length $26$, together with
explicit certified witnesses at lengths $21$ and $27$. No asymptotic claim is
made.**

For a length $n$, define

```math
\operatorname{Mult}(n)
:\Longleftrightarrow
\exists\,(u,z),\ \exists I\ne J\in\mathcal J_{u,z}:
\begin{cases}
n=u+z,\
\gcd(u,z)=1,\ 0<z<u,\ 2^n-3^u>1,\
E_D(I)=E_D(J),
\end{cases}
\tag{EIS-R36.1}
```

and

```math
\operatorname{Comp}(n)
:\Longleftrightarrow
\exists\,(u,z),\ \exists J\subsetneq I\in\mathcal J_{u,z}:
\begin{cases}
n=u+z,\
\gcd(u,z)=1,\ 0<z<u,\ 2^n-3^u>1,\
E_D(I)=E_D(J).
\end{cases}
\tag{EIS-R36.2}
```

Then the first multiplicity and comparability lengths are exactly

```math
\boxed{
\min\{n:\operatorname{Mult}(n)\}=21,
\qquad
\min\{n:\operatorname{Comp}(n)\}=27.}
\tag{EIS-R36.3}
```

More precisely, the complete endpoint census through length $26$ has only
two off-diagonal collisions. Both occur on $(n,u,z)=(21,13,8)$ and both are
incomparable. Consequently

```math
\boxed{
\forall n\le26,\ \forall(u,z),\ \forall J\subsetneq I
\text{ in the domain of (EIS-R36.2)},
\qquad E_D(J)\ne E_D(I).}
\tag{EIS-R36.4}
```

At $(n,u,z)=(27,17,10)$ there are certified comparable equal-endpoint pairs,
so (EIS-R36.4) is sharp.

**Proof.** The complete $22$-row census through $n\le23$ contains
$216{,}245$ canonical ideals. It has no collision for $n<21$ and exactly two
off-diagonal collisions through $n=23$, both on $(21,13,8)$ and both
incomparable. The exact `ED-1` audit exhausts the only four coprime positive
rows at lengths $24$, $25$, and $26$:

```math
\begin{array}{c|r|r}
(n,u,z)&\#\mathcal J_{u,z}&\#E_D(\mathcal J_{u,z})\\ \hline
(24,13,11)&104{,}006&104{,}006\\
(25,13,12)&208{,}012&208{,}012\\
(25,14,11)&178{,}296&178{,}296\\
(26,15,11)&297{,}160&297{,}160.
\end{array}
\tag{EIS-R36.5}
```

Thus those four endpoint maps are injective. Together the two censuses cover
all $1{,}003{,}719$ canonical ideals on every coprime positive row through
length $26$. The $(21,13,8)$ controls prove
$\operatorname{Mult}(21)$, while the certified $(27,17,10)$ coherent filter
proves $\operatorname{Comp}(27)$. The exclusions below those lengths and the
definitions (EIS-R36.1)--(EIS-R36.2) prove (EIS-R36.3)--(EIS-R36.4).
$\square$

**Compute Support.** The $n\le23$ census and its two collision records are
indexed by
[`2026-08-18-EIS-D12-compute.md`](../../../../../../working_data/endpoint-image-tractability/compute-returns/2026-08-18-EIS-D12-compute.md).
The exact four-row transition certificate, independent full replay, hashes,
and empty failure stream are recorded in
[`2026-08-30-RWZ-ed1-01.md`](../../../../../../working_data/root-word-zero-exclusion/compute-returns/2026-08-30-RWZ-ed1-01.md)
and
`working_data/root-word-zero-exclusion/IA14.2-ed1-01-summary.md`.
The length-$27$ comparable witnesses and complete pair census are certified
by `CTF-E15`--`CTF-E22`; the ED-1 hard control independently reconstructs one
such pair with nonzero endpoint, multiplier $m=7$, and six generators.

**Discussion.** Endpoint multiplicity begins six lengths before comparable
multiplicity. Thus the first failure of endpoint injectivity is a balanced
signed-component phenomenon, while the first coherent positive wrap is a
strictly later event. This exact finite separation does not constrain the
canonical zero fiber at length $27$ or beyond.

## Exact Open Boundary

The results above do not prove zero avoidance. They leave open:

1. a growing-modulus version of EIS-R14 with explicit dependence on $M$,
   requiring quantitative control beyond the fixed-$M$ positivity of the
   two-step gap in `EIS-R16`;
2. a full-$D$ maximum-fiber or pointwise rooted affine-return bound;
3. legal containment or exclusion of row-scale full-$D$ neutral
   configurations after the EIS-R12 capacity gate;
4. legal-domain connectivity and confluence after the ambient Pascal normal
   form of `EIS-R18`;
5. classification of truncated principal filters and multi-generator neutral
   filters beyond EIS-R15; and
6. a proof of the critical-type list-two bound or an exclusion using the
   exact dyadic--ternary three-point taxonomy;
7. a canonical rooted-to-Pascal/anchored construction below the $c_*$ loss
   budget that is genuinely different from the raw cyclic carry excluded by
   `EIS-R32`.
8. a coordinate-correct legal Frobenius rectification of the ambient rooted
   inversion circuit; reflection of the Frobenius $a$-coordinate changes the
   Pascal weight and cannot be suppressed.
9. passage from the exact free signed criterion of `EIS-R31` to a positive,
   $0/1$, one-sided legal filter with a decoded child; and
10. a proved zero-specific nonvanishing or rank statement for the centered
    rooted-ball residuals of `EIS-R34d` after conditioning on the complete
    cyclic arc census.
11. a target-anchored exclusion of the coherent positive wraps in
   `EIS-R35a`; `EIS-R35b` closes translation-blind carriers,
   `EIS-R35d` closes every nontrivial subgroup/CRT phase quotient on the
   certified $n=27$ descent translation orbit, `EIS-R35f` proves the same
   subgroup-phase boundary for occupancy on that orbit, and `EIS-R35c` shows
   that the complete anchored cover-difference field simply recovers the full
   endpoint map. Arbitrary nonhomomorphic target-sensitive compression and
   the canonical zero fiber remain open.
12. the zero-to-descent bridge `EIS-R35e.3`, or a direct target-occupancy
    theorem that bypasses neutral descent; endpoint multiplicity, coherent
    wraps, and defect classification do not supply this bridge.

## Source Map

- [Packet-13 / Direction-12 theory-return audit](../../../direct-exclusion/root-word-zero-exclusion/archive/audits/RWZ-SP13-return-audit.md)
- [Endpoint follow-up theory-return audit](../archive/audits/EIS-followup-return-audit.md)
- [Endpoint architectural-repair audit](../archive/audits/EIS-repair-return-audit.md)
- [Constrained Rho Families](../../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md)
- [Signed Descent Polygon](../../../descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md)
- [Order-Apéry Carry](../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md)
- [Sparse Zero-Avoidance](../../../direct-exclusion/sparse-zero-avoidance/results/sparse-zero-avoidance-results.md)
- [Tractability Boundary](../../tractability-boundary/results/tractability-boundary-results.md)
- [Cross-Row Structure](../../cross-row-structure/results/cross-row-structure-results.md)
- [Actual-Orbit Packing](../../../direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md)
- [Hard-edge return audit](../../../archive/intake-through-2026-09-09/IA-SP13.3-hard-edge-audit.md)
- [Post-returns theory audit](../../../archive/intake-through-2026-09-09/IA-post-returns-theory-audit.md)
