# FR01 — integrated state and spectrum results

Date: 2026-10-03. Status: independently reviewed FR01-local integration.
Dedicated FR01 result object, revision 1. This file follows the
[results standard](../../../../../../results-file-standard.md) for statements,
proofs and scope. Its FR01-local labels do not promote these statements into
the repository-wide theorem index or another canonical workspace.
[Integration and pruning receipt](../../2026-10-03-fr01-FPLAN1-05-int.md).

The frontier row remains unexcluded. This object consolidates the minimal
reviewed state mechanism, its consequences, and the spectrum/representation
interfaces. Source-specific projected arithmetic and computational evidence
remain preserved at their sources and are classified in the receipt.

## Common Result Context

Fix the coprime row

```math
(n,u,z)=(217976794617,137528045312,80448749305),\quad n=u+z,
D=2^n-3^u>0,\quad \Lambda=2^n/3^u,
\quad\varepsilon=\log_2\Lambda.
\tag{FR01.C1}
```

The certified row bounds used here are

```math
0<\Lambda-1<2^{-40},\qquad 0<u\varepsilon<\tfrac14,
\qquad u<2^{38}.
\tag{FR01.C2}
```

**Imported proved.** These bounds are from OAC-R22 and RR-R33 at the source versions identified
in the [original prior map](../../2026-10-02-fr01-FPLAN1-01-files/prior-map.md).
Set $U_t=\lfloor tz/u\rfloor$, $m_t=t+U_t=\lfloor tn/u\rfloor$,
$a_t=U_{t+1}-U_t$. A legal bridge has integer heights
$L_0=L_u=0$, $L_t\ge0$, $L_{t+1}\le L_t+a_t$; hence $L_1=0$.
Put

```math
B_t=m_t-L_t,\quad e_t=B_{t+1}-B_t\ge1,\quad
A_t=3^t2^{L_t-m_t},\quad
\rho(L)=\sum_{t=0}^{u-1}3^{u-1-t}2^{B_t}.
\tag{FR01.C3}
```

The state hypotheses below are retained by FR-state/R2/C. They are the
subset of its predicates needed in these proofs, not a replacement definition
of the entire frozen carrier. There is one common injective assignment of
positive odd integers $S=\{X_0,\ldots,X_{u-1}\}$, with $x=X_0$ and

```math
2^{71}\le\min_tX_t\le x<2^{75},\quad
A_tx<X_t<\Lambda A_tx\ (0<t<u),\quad
v_2(3X_t+1)=e_t,\quad f(X_t)=\frac{3X_t+1}{2^{e_t}}.
\tag{FR01.C4}
```

No prescribed successor equality is assumed. At declared depth $k$, the
common incoming/shifted-successor genealogy supplies the congruences

```math
M_k=2\cdot3^k,\quad Y_t=f(X_{t-1}),\quad
Y_t\equiv X_t\pmod{M_k},\quad
E_t=(Y_t-X_t)/M_k\in\mathbb Z,
\tag{FR01.C5}
```

with cyclic indices. This is the AOP-R46 common-witness observation,
not independently chosen residues or additional incidence.
J3 further requires, on this same assignment,

```math
\sum_tY_t=\sum_tX_t,\qquad\prod_tY_t=\prod_tX_t.
\tag{FR01.C6}
```

The M tier adds multiset equality $f(S)=S$. A genuine represented target has
$Y_t=X_t$ at every phase; it is a positive cycle of least odd period $u$.
R2 additionally retains the reviewed necessary projections

```math
\#\{t:L_t\le4\}\ge3370832656,\qquad
\#\{t:L_t\le60\}\ge6301200000.
\tag{FR01.C7}
```

These are consequences of the target zero anchor, not independent costs.
R2 does not import the full weighted identity equivalent to $Dx=\rho(L)$.
Its complete definition and reviewed inclusion are in
[GECKO/06](../../2026-10-03-fr01-GECKO-06-work.md), reviewed in
[SLOTH/01 Entry 13](../../2026-10-02-fr01-SLOTH-01-work.md).

## FR01-R1 — literal incidence identifies the phase

**Status: Proved.** Consolidates reviewed QUAIL-Q3.
Under FR01.C1–C4,

```math
f(X_t)\in S\ \Longrightarrow\ f(X_t)=X_{t+1}
\qquad(1\le t\le u-2).
\tag{FR01-R1.1}
```

**Proof.** Write $q_t=[tn]_u$ and $b_t=\log_2A_t$.
Coprimality gives pairwise distinct nonzero $q_t$ for $0<t<u$, and

```math
b_t=L_t+q_t/u-t\varepsilon/u,\qquad
u(b_t-b_s)=K-(t-s)\varepsilon,\quad K\in\mathbb Z\setminus\{0\}.
\tag{FR01-R1.2}
```

Thus $|b_t-b_s|>3/(4u)$ while each corridor has logarithmic width
$\varepsilon<1/(4u)$. Distinct nonroot corridors have a logarithmic gap
greater than $1/(2u)$. Also $b_t>0$, so all are above $x$.
Their absolute gap exceeds
$x(2^{1/(2u)}-1)>x\log(2)/(2u)>2^{31}$.
Since $A_{t+1}=3A_t/2^{e_t}$, the intrinsic image of phase $t$ lies in
the phase-$(t+1)$ corridor translated by $2^{-e_t}\le1/2$.
It cannot meet any wrong nonroot corridor or the root. There is only one
selected state in the remaining phase corridor. This proves FR01-R1.1.
$\square$

**Scope.** This is conditional on literal membership in $S$; it does not
force that membership. No multiset, product or moment premise is used.
Source: [QUAIL/02 Q3](../../2026-10-02-fr01-QUAIL-02-rev.md), independently
accepted in [GECKO/07](../../2026-10-03-fr01-GECKO-07-rev.md) and
[PANDA/02](../../2026-10-03-fr01-PANDA-02-rev.md).

## FR01-R2 — corridor and genealogy force low-height seams

**Status: Proved.** Merges the reviewed KOALA-K2 / GECKO-S2 / LEMUR-L5 lineage.
**Bound Result.** Under FR01.C1–C5,

```math
\begin{aligned}
0<t<u,\ M_k>2^{L_t+36}&\Longrightarrow Y_t=X_t,\\
M_k>2^{35}&\Longrightarrow Y_0=X_0.
\end{aligned}
\tag{FR01-R2.1}
```

**Proof.** For an interior target, the source/image corridor relation in the
preceding proof gives
$|Y_t-X_t|< (\Lambda-1)A_tx+1/2<2^{L_t+36}+1/2$;
the same bound holds when the source is the exact root endpoint.
Here $A_t<2^{L_t+1}$. For the root target, $A_u=1/\Lambda$ yields
$|Y_0-x|<(1-1/\Lambda)x+1/2<2^{35}+1/2$.
The differences are integers, so they are at most the respective powers of
two in absolute value. They are also multiples of $M_k$. A modulus larger
than that bound forces zero. $\square$

At $k=60$, $M_{60}>2^{96}$, so every target with height at most 60 is
exact, including both targets $0$ and $1$. R2's second population projection
therefore guarantees at least $6301200000$ exact seams. This does not bound
the remaining support by three or control its dispersion.
Source/review: [LEMUR/01 L5](../../2026-10-02-fr01-LEMUR-01-work.md),
[GECKO/04](../../2026-10-02-fr01-GECKO-04-rev.md).

## FR01-R3 — defect exit and the support ledger

**Status: Proved.** Consolidates independently accepted GECKO-D1/D3/D5.
Use $k=60$ and write $M=M_{60}$.

```math
E_t\ne0\Longrightarrow L_t\ge61\ \text{ and }\ Y_t\notin S.
\tag{FR01-R3.1}
```

**Proof.** FR01-R2 gives the height condition and shows $t\notin\{0,1\}$.
Its predecessor is in the interior source range of FR01-R1. Membership
$Y_t\in S$ would force $Y_t=X_t$, a contradiction. $\square$

**Bound Result.** At J3,

```math
|\operatorname{supp}E|\notin\{1,2\}.
\tag{FR01-R3.2}
```

**Proof.** First moment gives $\sum_tE_t=0$, excluding support one.
For support two at $a,b$, cancellation of all exact seams in FR01.C6 gives
equal sums and products of $(Y_a,Y_b)$ and $(X_a,X_b)$. They are the roots
of the same monic quadratic, hence the same unordered pair. Both images
then belong to $S$, contradicting FR01-R3.1. No global cycle-length floor
is required for this depth-60 proof. $\square$

For support three, after relabelling there are integers $p,q\ge1$ and
$\sigma\in\{-1,1\}$ with the necessary conditions

```math
(E_a,E_b,E_c)=\sigma(p,q,-p-q),\quad
(X_a+\sigma Mp)(X_b+\sigma Mq)(X_c-\sigma M(p+q))=X_aX_bX_c,
\quad Y_a,Y_b,Y_c\notin S.
\tag{FR01-R3.3}
```

The sign is not normalized away. These equations do not supply intrinsic
images, phase corridors or a common integer witness. They neither establish
nonemptiness nor exclude this branch. Support zero is the fully closed target
branch; support at least four remains unrestricted by the sparse analysis.
Source/reviews: [GECKO/08](../../2026-10-03-fr01-GECKO-08-work.md),
[PANDA/02 Entry 10](../../2026-10-03-fr01-PANDA-02-rev.md),
[ZEBRA/03](../../2026-10-03-fr01-ZEBRA-03-work.md),
[SLOTH/02](../../2026-10-03-fr01-SLOTH-02-rev.md).

## FR01-R4 — multiset reconstruction and permutation pruning

**Status: Proved.** Under FR01.C1–C4 and multiset equality $f(S)=S$, every
prescribed seam is exact and

```math
f(X_t)=X_{t+1}\ (t\bmod u),\qquad Dx=\rho(L).
\tag{FR01-R4.1}
```

**Proof.** Distinctness makes $f|_S$ a permutation. FR01-R1 fixes the images
of sources $1,\ldots,u-2$. The unused targets are $X_0,X_1$.
Legality gives $e_0=1$, hence $f(x)=(3x+1)/2>x$; thus $f(X_0)=X_1$.
The last image must be $X_0$. Composing the recurrences
$2^{e_t}X_{t+1}=3X_t+1$ gives the numerator identity with FR01.C3.
Distinctness gives least odd period $u$. $\square$

Consequently represented genuine targets and R2/M are equivalent at the
prescribed recurrence level. This is reconstruction, not an impossibility proof.
At depth 60, any nonzero error realized by a wrong selected-state landing
contradicts FR01-R3.1 already at C. In particular,

```math
(X_a,X_b,X_c)=(R,R+M,R+2M),\quad
(Y_a,Y_b,Y_c)=(X_b,X_c,X_a)
\tag{FR01-R4.2}
```

and its reversed permutation cannot extend to the full retained C carrier.
K9 and its six-case descendants remain weak-projection algebra only.
This does not refute their correctly scoped arithmetic.
Source: GECKO/08 D2/D4, with the reviews attached to FR01-R3; L13–L15 scope
repair independently accepted in [MOOSE/03](../../2026-10-03-fr01-MOOSE-03-rev.md)
and adopted in [LEMUR/08](../../2026-10-03-fr01-LEMUR-08-int.md).

## FR01-R5 — observation kernels and fixed-partition linear absorption

**Status: Proved.** This section changes domain to abstract finite observation
maps; no feasible FR01 assignment is asserted.
Let $E\in\mathbb Z^V$ and $V=\bigsqcup_{j=1}^r I_j$ be a partition into nonempty classes, choose
distinct integer labels $c_j$, and put
$P_j(T)=\prod_{i\ne j}(T-c_i)$ and
$K_E(T)=-\sum_j(\sum_{t\in I_j}E_t)P_j(T)$.

```math
\ker(E\mapsto K_E)=
\bigoplus_j\{(E_t)_{t\in I_j}:\sum_{t\in I_j}E_t=0\},
\qquad \operatorname{rank}_{\mathbb Z}\ker=|V|-r.
\tag{FR01-R5.1}
```

**Proof.** Evaluating a linear combination of the $P_j$ at $c_j$ shows their
linear independence. Thus $K_E=0$ exactly when each class sum vanishes;
each class contributes a free augmentation kernel of rank $|I_j|-1$.
The equivalent first-order observation in PANDA-C5 has this same class-sum
factorization over the rationals. Reduction modulo a modulus can enlarge its
kernel; the rational independence argument must not be reused over that ring.
$\square$

Every observation invariant under $\prod_j\operatorname{Sym}(I_j)$ has equal
values on each permutation orbit by definition. It therefore cannot distinguish
phase assignments in the same orbit. This is an observation limitation, not a
claim that every permuted assignment obeys intrinsic or corridor constraints.

For a square integer matrix $A\in\mathbb Z^{m\times m}$ with Smith form
$\operatorname{diag}(1,\ldots,1,D)$ and any $q\ge1$,

```math
\ker(A^T\bmod q)\cong\{s\in\mathbb Z/q:Ds=0\}
\cong\mathbb Z/\gcd(D,q).
\tag{FR01-R5.2}
```

**Proof.** Integer unimodular Smith transforms remain invertible modulo $q$.
In diagonal coordinates the first coordinates vanish and the last is killed
by $D$, giving the displayed cyclic kernel. $\square$

PANDA-C1 supplies that Smith form for its fixed cyclic block matrix. This
applies only to fixed-partition, state-free linear residual combinations.
It makes no claim about endpoints, nonlinear observations or comparison across
partitions. These general algebraic facts are consolidations/corollaries,
not newly independent Collatz obstructions. Source/reviews:
[KOALA/06](../../2026-10-03-fr01-KOALA-06-work.md),
[PANDA/02 Entry 11](../../2026-10-03-fr01-PANDA-02-rev.md).

## FR01-R6 — complete-spectrum carry and its trajectory interpretation

**Status: Proved.** This section changes domain: let $I$ be a finite poset,
$\mathcal U(I)$ its upper filters, $M_H\in\mathbb Z_{\ge0}$ an additive
cell-mass valuation with $M_\varnothing=0$, and $D>0$ odd. Fix $n\ge2$.
For $b\ge2$, set

```math
Q_b=2^{n-2+b},\quad r_b(H)=[D^{-1}M_H]_{Q_b},\quad
r_{b+1}(H)=r_b(H)+\lambda_b(H)Q_b,\quad\lambda_b(H)\in\{0,1\}.
\tag{FR01-R6.1}
```

For $U=F\cup G$, $A=F\cap G$ there is $c_b\in\{-1,0,1\}$ such that

```math
r_b(U)+r_b(A)-r_b(F)-r_b(G)=c_bQ_b,\qquad
c_b+\lambda_b(U)+\lambda_b(A)-\lambda_b(F)-\lambda_b(G)=2c_{b+1}.
\tag{FR01-R6.2}
```

**Proof.** Mass additivity gives $M_U+M_A=M_F+M_G$, so the residue
difference is a multiple of $Q_b$. Each residue is in $[0,Q_b)$; the
difference is strictly between $-2Q_b$ and $2Q_b$. Substitution of the lift
formula at depth $b+1$ proves the recurrence. $\square$

Write $T(y)=(3y+1)/2$ for odd $y$ and $T(y)=y/2$ for even $y$.
For a genuine positive coprime Collatz zero parent on the row, the RR filter
dictionary supplies $M_H=S_+(H)$, contained child $K_H$, and rational root
$x_{K_H}=x+4M_H/D$. The canonical integer $Y_b(H)=x+4r_b(H)$ agrees with
the periodic child for $n+b$ physical bits, because

```math
x_{K_H}-Y_b(H)=4(M_H-Dr_b(H))/D\in2^{n+b}\mathbb Z_{(2)}.
\tag{FR01-R6.3}
```

Here $\mathbb Z_{(2)}$ denotes rationals of odd denominator. The usual
parity-cylinder correspondence, imported from RR-R20, turns this congruence
into that finite trajectory agreement. Its return is

```math
T^nY_b(H)=x+4\frac{3^ur_b(H)+M_H}{2^n}.
\tag{FR01-R6.4}
```

It agrees for one further bit iff $\lambda_b(H)=0$. Modulo two,
FR01-R6.2 says a nonzero $c_b$ gives an odd number of next-bit failures among
the four canonical trials. No useful nonzero carry is forced. The empty filter
has $r_b=\lambda_b=0$ at every depth and cannot be treated as a failing trial.
The raw carry law and formal coordinate identities are ambient; the ordinary
integer trajectory semantics use the zero root. The depth-indexed starts are
not one fixed integer. No map into R2's selected phase states follows.

Source/reviews: [TAPIR/02 C2](../../2026-10-03-fr01-TAPIR-02-work.md),
[ZEBRA/02](../../2026-10-03-fr01-ZEBRA-02-work.md),
[LEMUR/07](../../2026-10-03-fr01-LEMUR-07-rev.md),
[LEMUR/08](../../2026-10-03-fr01-LEMUR-08-int.md).

## FR01-R7 — fixed-source persistence is exact neutral attainment

**Status: Proved.** With FR01-R6's fixed $D,M_H$, for a fixed integer
$m\ge0$,

```math
m=r_b(H)\text{ for unbounded }b
\quad\Longleftrightarrow\quad Dm=M_H
\quad\Longleftrightarrow\quad
m=r_b(H)\text{ for every sufficiently large }b.
\tag{FR01-R7.1}
```

**Proof.** Unbounded equality makes $Dm-M_H$ divisible by arbitrarily large
powers of two, so it is zero. Conversely, equality $Dm=M_H$ makes $m$ the
least residue whenever $Q_b>m$. $\square$

Thus a depth-dependent family of finite matches supplies no fixed-source
attainment. On a zero parent, neutral mass gives an integer contained-child
root; this theorem does not force any nonempty proper neutral filter.
Source: [TAPIR/03](../../2026-10-03-fr01-TAPIR-03-rev.md), independently
accepted in LEMUR/08. It is a symbolic consequence of the existing residue
dictionary, not an additional mass resource.

## Open boundary and retained coverage

No theorem here excludes the frontier row or an entire one of its sixteen
surviving head classes. The reviewed residuals are:

| Residual | Exact unresolved obligation |
|---|---|
| Closed target | Contradict the positive zero-defect target; reconstruction is insufficient. |
| Non-M J3 | Establish feasibility or impossibility with intrinsic exceptional images outside $S$, including unrestricted support three. |
| Larger support | Control support at least four and dense/high placement without substituting scalar counts for placement. |
| Spectrum transfer | Force an attained child or return/aggregate relation to named parent states; carry structure alone supplies no such relation. |

All head/root/legal-tail fibers remain unexcluded and in the coverage obligations. Reviewed T1/T2/G2 endpoint
compression is retained as supporting boundary information, not whole-row
coverage. MOOSE-D2's analytic statement is reviewed, but its exact sixteen-value
table still lacks the independent numerical replay identified at closeout; that
table is not a premise of these results. No new research computation was used.

## Source map

The [integration receipt](../../2026-10-03-fr01-FPLAN1-05-int.md) records exact
source versions, all ten returns, review dispositions, nonselected claims,
global/local placement decisions and pruning. Mathematical provenance is given
beside each result. New source corrections require a new object revision;
historical agent contributions and frozen direction bytes remain preserved.
