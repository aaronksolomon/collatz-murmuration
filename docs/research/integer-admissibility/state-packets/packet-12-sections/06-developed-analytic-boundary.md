## 6. Developed Analytic-Route Boundary

Assume the positive coprime fixed-row context of Section 4. This section
records the exact analytic mechanisms that remain valid and the precise
points at which their developed exclusion roles stop.

### 6.1 Sparse support forbids ordinary mixing

$[\mathrm P]$ **Sparse-support barrier (`SZA-R1`).** Let

```math
\mathcal L_{u,z}:=\operatorname{Legal}(a),
\qquad
N_{u,z}:=|\mathcal L_{u,z}|=\frac1n\binom nu,
```

and let $\chi:\mathcal L_{u,z}\to\mathbb Z/D\mathbb Z$ be any fixed-row
obstruction presentation. Define

```math
\mu_\chi(r)
:=\frac1{N_{u,z}}
\#\{L\in\mathcal L_{u,z}:\chi(L)=r\},
\qquad
s_\chi:=|\operatorname{supp}\mu_\chi|,
```

```math
\widehat\mu_\chi(k)
:=\sum_{r\bmod D}\mu_\chi(r)e^{2\pi i kr/D}.
```

If $U_D$ is uniform probability measure on $\mathbb Z/D\mathbb Z$, then

```math
\boxed{
\|\mu_\chi-U_D\|_{\mathrm{TV}}
\ge1-\frac{s_\chi}{D}
\ge1-\frac{N_{u,z}}D.}
\tag{IA-SP12R-6.1}
```

Parseval and Cauchy--Schwarz give

```math
\boxed{
\sum_{k=1}^{D-1}|\widehat\mu_\chi(k)|^2
\ge\frac D{s_\chi}-1
\ge\frac D{N_{u,z}}-1.}
\tag{IA-SP12R-6.2}
```

Along coprime positive rows with
$u/n\to\theta_*:=1/\log_2 3$,

```math
\frac{N_{u,z}}D=2^{-c_*n+o(n)},
\qquad
\frac D{N_{u,z}}=2^{c_*n+o(n)},
```

```math
c_*:=1-H_2(\theta_*)
=0.0500444728116696\ldots,
\tag{IA-SP12R-6.3}
```

where $H_2$ is binary entropy. Thus the obstruction distribution is
asymptotically far from uniform and has exponentially forced aggregate
nontrivial Fourier energy. This rules out ordinary uniform-mixing and
aggregate-decay arguments. It neither locates that energy nor controls the
target-specific signed sum in (IA-SP12R-4.7).

### 6.2 Local cube cancellation does not globalize through the complete cover

$[\mathrm P]$ **Boolean-cube cancellation (`SZA-R3`).** Suppose a legal
family contains an additive cube

```math
I_\sigma=I_0\cup\{c_j:\sigma_j=1\},
\qquad
\chi(I_\sigma)
\equiv\chi(I_0)+\sum_{j=1}^m\sigma_jw_j\pmod D
```

for every $\sigma\in\{0,1\}^m$. Its Fourier sum factors exactly as

```math
\boxed{
Z_{\mathrm{cube}}(k)
=e^{2\pi i k\chi(I_0)/D}
\prod_{j=1}^m(1+e^{2\pi i kw_j/D}),}
\tag{IA-SP12R-6.4}
```

```math
\boxed{
|Z_{\mathrm{cube}}(k)|
=2^m\prod_{j=1}^m
\left|\cos\left(\pi\frac{kw_j}D\right)\right|
\le
2^m\exp\left(
-c_0\sum_{j=1}^m
\left\|\frac{kw_j}D\right\|_{\mathbb R/\mathbb Z}^2
\right),}
\tag{IA-SP12R-6.5}
```

for an absolute $c_0>0$.

$[\mathrm P]$ **Complete-cover redundancy (`SZA-R7`, `SZA-R13`).** Every
legal bridge $L$ has a canonical legal cube of dimension $\delta(L)-1$.
For a vertex $V$, put

```math
\mathcal R(V)
:=\{t\in\{1,\ldots,u-1\}:V_t>0,\ g_t(V)>0\}.
```

The canonical cubes containing $V$ are indexed by the subsets of
$\mathcal R(V)$, so

```math
\boxed{
m_{\mathrm{cube}}(V)
=2^{|\mathcal R(V)|}.}
\tag{IA-SP12R-6.6}
```

The total incidence count is

```math
\boxed{
\sum_{L\in\mathcal L_{u,z}}|C(L)|
=\sum_{\delta\ge1}N_\delta(u,z)2^{\delta-1}.}
\tag{IA-SP12R-6.7}
```

Along the rows of (IA-SP12R-6.3), its mean multiplicity satisfies

```math
\boxed{
\frac{\sum_L|C(L)|}{|\mathcal L_{u,z}|}
=2^{\kappa_{\mathrm{cube}}n+o(n)},
\qquad
\kappa_{\mathrm{cube}}
=0.2512270195\ldots.}
\tag{IA-SP12R-6.8}
```

Hence the complete canonical-cube family is not a partition or a
bounded-overlap cover. The product-cosine estimate is a valid local
cancellation mechanism, but absolute aggregation over this complete cover
loses an exponential overlap factor. This does not exclude a sparse selected
matching, a signed resolution, or a nonabsolute global argument.

### 6.3 Fixed bounded-seam inversion fails on its tested domain

$[\mathrm E]$ **Bounded-seam failure panel (`SZA-E1`).** The preregistered
inverse-envelope census was exhaustive on

```math
(n,u)\in\{(12,7),(13,8),(18,11),(21,13)\}.
```

It evaluated $25$ occupied heights, $295{,}681$ canonical
conjugacy-reduced frequencies, $4{,}635{,}286$ nonzero $(k,H)$ pairs, and
$111{,}246{,}864$ thresholds over

```math
(S,K)\in\{1,2,3,4\}\times\{1,2,4,8,16,32\}.
```

No pair $(S,K)$ qualified. At the broadest threshold $(4,32)$, the
unclassified $L^1$ masses on the four rows were

```math
0.8538286,
\qquad
0.9376595,
\qquad
0.9961625,
\qquad
0.9993657,
\tag{IA-SP12R-6.9}
```

and the unclassified envelope attained the full row envelope on every row.
Thus the declared fixed bounded-complement/bounded-seam classifier fails on
this complete finite panel. No asymptotic conclusion, growing-complexity
inverse exclusion, or statement about every Fourier architecture follows.

### 6.4 One-event-per-level charging has insufficient capacity

$[\mathrm P]$ **Capacity barrier (`IA-R2.27`, `SSR-R5`).** Let

```math
B(L):=\sum_{h=1}^H|\partial_zJ_h|.
```

By (IA-SP12R-3.8),

```math
\boxed{
B(L)=2\operatorname{rise}(L),
\qquad
2H\le B(L)\le2z.}
\tag{IA-SP12R-6.10}
```

For every set of active levels $X\subseteq\{1,\ldots,H\}$,

```math
\boxed{
|X|-B(L)
\le H-2H
=-H<0.}
\tag{IA-SP12R-6.11}
```

Therefore activity counted at most once per height cannot overload the
ordinary unit-capacity superlevel boundary. This closes the class,
full-order, and residual-change charging baselines in which each level
contributes at most one event.

$[\mathrm E]$ **Finite activity census (`SSR-E1`, activity projection).** On
every coprime positive row with $u+z\le18$, an exact enumeration covered
$13$ rows, $5{,}840$ nonzero legal chains, and $14{,}640$ intermediate
levels. Every class, full-additive-order, and residual-change signature had
negative unit-capacity deficit, as (IA-SP12R-6.11) requires. Coordinatewise
carry activity, which permits multiplicity at a level, had deficit

```math
\begin{array}{c|rrrr}
\text{sign}&>0&=0&<0&\text{maximum}\\ \hline
\text{chain count}&5572&101&167&50.
\end{array}
\tag{IA-SP12R-6.12}
```

This finite census shows that raw carry multiplicity frequently defeats the
unit-capacity count. It does not show that carry multiplicity is always
abundant, that it correlates with terminal closure, or that no stronger
weighted charge exists.

### 6.5 Exact analytic nonclaim

The developed failures have the precise form

```math
\boxed{
\begin{gathered}
\text{sparse support}
\Longrightarrow
\text{uniform mixing and aggregate Fourier decay unavailable},\\
\text{local cube cancellation}
\not\Longrightarrow
\text{global cancellation through the complete canonical cover},\\
\text{fixed bounded-seam inversion}
\text{ fails on its exact four-row panel},\\
\text{one event per level}
\Longrightarrow
\text{strictly insufficient boundary load}.
\end{gathered}}
\tag{IA-SP12R-6.13}
```

These conclusions close the developed uniform-mixing, complete-cover cube,
fixed bounded-seam, and one-event-per-level architectures at their stated
scopes. They do not imply that every Fourier method, every
multiplicity-bearing space--scale law, every terminal-only identity, or
fixed-row analytic exclusion is impossible. The zero-fiber statement
(IA-SP12R-O1) remains open.
