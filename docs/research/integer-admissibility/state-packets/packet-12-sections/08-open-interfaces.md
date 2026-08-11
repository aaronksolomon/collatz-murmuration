## 8. Open Interfaces

The positive coprime problem remains exactly (IA-SP12R-O1). Sections 5--7
remove several formerly separate-looking local interfaces, but they do not
settle the common zero fiber. The interfaces below are specifications of
unproved implications, not ranked directions.

### 8.1 Common unresolved object

For fixed $(u,z)$ define the primitive legal group-algebra enumerator

```math
\mathcal P_{u,z}(X)
:=\sum_{\substack{
\mathbf e^\bullet\in\mathscr E_{u,z}\\
w(L(\mathbf e^\bullet))\text{ primitive}
}}
X^{\operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)}
\quad\text{in }\mathbb Z[G].
\tag{IA-SP12R-8.1}
```

Its identity coefficient is

```math
\boxed{
[X^0]\mathcal P_{u,z}(X)
=\#\left\{
\mathbf e^\bullet:
w(L(\mathbf e^\bullet))\text{ primitive},
\ \operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)=0
\right\}.}
\tag{IA-SP12R-8.2}
```

By Section 4 this is also the number of primitive nontrivial legal flat
cores satisfying

```math
C_L(\gamma^{-1})\equiv0\pmod D.
\tag{IA-SP12R-8.3}
```

Thus mask-chain nonintersection, flat-core kernel avoidance, pointwise tower
exclusion, and target-specific Fourier cancellation are formulations of the
same vanishing assertion

```math
\boxed{[X^0]\mathcal P_{u,z}(X)=0.}
\tag{IA-SP12R-O2}
```

They are not four independent obstructions.

### 8.2 Exact global legal-language identity

$[\mathrm O]$ A global-identity discharge consists of an exact determinant,
reciprocity, factorization, representation decomposition, involution, or
other whole-language identity for $\mathcal P_{u,z}$ or an equivalent
primitive legal enumerator, together with a proof that

```math
\boxed{
\text{the identity and legal hypotheses}
\Longrightarrow
[X^0]\mathcal P_{u,z}(X)=0.}
\tag{IA-SP12R-O3}
```

Character orthogonality (IA-SP12R-4.7), a re-expression of the endpoint
class, or cancellation on isolated local cubes does not by itself discharge
this interface. The required implication must use a global relation across
the complete primitive legal language and control the identity coefficient
without assuming the desired nonattainment.

### 8.3 Archimedean--arithmetic separator

$[\mathrm O]$ A norm-separator discharge consists of an explicitly defined
integer $N(L)$, possibly the absolute norm of a declared algebraic integer,
for every primitive nonzero legal $L$, and proofs of

```math
\boxed{
C_L(\gamma^{-1})\equiv0\pmod D
\Longrightarrow
D\mid N(L),}
\tag{IA-SP12R-O4a}
```

```math
\boxed{
L\text{ legal and primitive}
\Longrightarrow
0<|N(L)|<D.}
\tag{IA-SP12R-O4b}
```

The two conclusions are incompatible and would prove positive exclusion.
The strict bound and nonvanishing must follow from the legal
semimodule/support geometry or another exact structure; a random-residue
model, finite no-hit census, or unproved cancellation estimate is
insufficient.

### 8.4 Actual-orbit or cross-row invariant

$[\mathrm O]$ An outside-row discharge consists of an observable
$\mathcal J$ attached either to the ordered integer orbit itself or to an
exact relation among distinct rows, with all of the following proved:

```math
\boxed{
\begin{gathered}
\mathcal J\text{ has an exact evolution or comparison law},\\
\mathcal J\text{ is not determined solely by }
\operatorname{Obs}_{\mathrm{mask}}\text{ or its canonical tower},\\
\text{positive integrality and periodicity force incompatible values of }
\mathcal J.
\end{gathered}}
\tag{IA-SP12R-O5}
```

The second clause is essential: a new notation for the same endpoint class,
or an additive fixed-row observable factoring through $G$, remains inside
the already reconstructed system. The third clause requires a deterministic
terminal contradiction, not merely typical drift or numerical separation.

### 8.5 Legal kernel-core construction or exclusion

$[\mathrm O]$ The flat-core interface is intrinsically two-sided. For a
nonzero primitive legal profile, the polynomial

```math
C_L(Y)=(1-Y)\sum_{m\in\Delta_L}Y^m
```

must retain

```math
[Y^j]C_L(Y)\in\{-1,0,1\},
\qquad
C_L(1)=1,
\tag{IA-SP12R-8.4}
```

and its support must arise from a normalized legal
$\Gamma_{u,z}$-semimodule. A complete discharge is either

```math
\boxed{
\exists L\ne0\text{ primitive and legal}:
C_L(\gamma^{-1})\equiv0\pmod D,}
\tag{IA-SP12R-O6a}
```

which constructs a positive integer-admissible counterexample, or

```math
\boxed{
\forall L\ne0\text{ primitive and legal}:
C_L(\gamma^{-1})\not\equiv0\pmod D,}
\tag{IA-SP12R-O6b}
```

which is positive exclusion.

At the evaluation point $Y=\gamma^{-1}$ one has

```math
2Y^u=1,
\qquad
3Y^n=1
\pmod D.
\tag{IA-SP12R-8.5}
```

Accordingly a candidate syzygy may use the relations
$2Y^u-1$, $3Y^n-1$, and $D$, but it must also preserve every constraint in
(IA-SP12R-8.4) and the full semimodule legality conditions. An unrestricted
polynomial-kernel element is not a legal core. A scalable legal near-kernel
family may refute a proposed separator, but does not itself establish
(IA-SP12R-O6a).

### 8.6 Fixed-row novelty firewall

$[\mathrm P]/[\mathrm N]$ The retained theorems impose the following exact
boundary on any proposed fixed-row interface, where $\mathcal B$ is an
abelian group:

```math
\boxed{
\begin{gathered}
\phi:\mathbb Z^u\to\mathcal B\text{ additive},
\quad
\mathsf A\mathbb Z^u\subseteq\ker\phi
\Longrightarrow
\phi\text{ factors through }G\cong\mathbb Z/D\mathbb Z,\\
\mathbf e^\bullet
\Longrightarrow
\text{the complete canonical residual, carry, parent, and suffix data},\\
\text{tower cut}
\Longrightarrow
\text{target transport with unchanged additive order},\\
\text{one-level parent}
\Longrightarrow
\text{automatic local binary and ternary compatibility}.
\end{gathered}}
\tag{IA-SP12R-8.6}
```

Therefore an additional coordinate, deeper window, additive congruence,
local valuation condition, or reconstructed tower statistic is not an
independent interface unless accompanied by a new coercive theorem. This is
a noncompression boundary for the developed structures, not a theorem that
all possible fixed-row or analytic observables factor through $G$.

The exact OAC interface of Section 7 remains separate because it asks for a
legal containment theorem, not another additive invariant. Its unresolved
content is precisely ER/MCC, especially the production or exclusion of a
proper neutral upper filter.

### 8.7 Signed and noncoprime closure remain separate

$[\mathrm O]$ **Negative determinant.** For $D<0$, put $Q:=|D|$. The signed
closure equivalence (IA-SP12R-3.10) remains valid, but positive Green,
repayment, and weighted-ideal inequalities do not transfer. The
low-descent classification gives only the cycles $-1,-5,-17$ for
$\delta\le2$. The all-rank problem is the separate assertion that every
primitive legal candidate with $\delta\ge3$ avoids the signed zero fiber.

$[\mathrm O]$ **Positive noncoprime sheets.** For $D>0$ and
$d:=\gcd(n,u)>1$, full closure is the sheet condition

```math
\mathcal V_L^{[H]}\in f_d\mathscr K_d
\tag{IA-SP12R-8.7}
```

from (IA-SP12R-3.13). Reduction modulo
$D_{\mathrm{red}}=2^{n/d}-3^{u/d}$ is necessary but insufficient. The open
problem is to exclude every least-period full-$D$ zero sheet profile, or to
produce a valid contained neutral filter/proper-period reduction for every
survivor. Scalar reduced-row vanishing cannot replace the full sheet test.

Neither of these domains is resolved by the failure of the developed
positive coprime bridge-local or Fourier mechanisms.
