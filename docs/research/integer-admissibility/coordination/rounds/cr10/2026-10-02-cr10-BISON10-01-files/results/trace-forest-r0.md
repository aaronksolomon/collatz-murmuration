# BISON10 B2 — Bounded all-phase integer-trace forests

Created 2026-10-02 12:47 -0700 (America/Los_Angeles). Object TF/R0.
Owner: BISON10/01. Status: author proof, independent review pending; not promoted.
Parent contribution: [BISON10/01](../../2026-10-02-cr10-BISON10-01-work.md#m1).

## Delta and exact scope

This is a proposed method-boundary theorem for a precisely declared separate-window relaxation. It is not a positive integer zero, an exact-J2 witness, or a family satisfying every previously known cycle restriction. In particular, local windows at the same phase are not identified with each other. The construction makes that missing identification maximally visible: no selected parent state's successor belongs to the selected parent set.

Compared with CR08 LOP8/26 C1, the new obligation is bounded, same-root, all-phase realization rather than an unbounded lift of a single repeated trace. Compared with the reviewed CR09 CIR9A/06 C14–C16 and RUNE9/05 C14/C15 composition, the differences are variable near-critical row size, bounded-height parents, centered traces at every phase, growing depth, and two product-bracketing assignments sharing one root. This does not import P4's run-code, basin, unresolved R28 shifts or exact J2. It is not a monotone strengthening of that different P4 carrier.

### TF/R0 observation model and soundness

Fix one legal parent word, one root value and an observation depth. A model witness consists of one integer anchor per phase and the exact centered local trajectory through that anchor. Retain:

1. The same positive coprime row, all legal heights and the full ordered gap word.
2. One root shared by every ceiling and every phase inventory; it is selected exactly once.
3. Distinct positive odd anchors, their exact incoming and outgoing words, and integral positive odd, 3-free local nodes through the stated depth.
4. The same-root CBR-Z.7 ceiling at every observed odd node, using that node's phase label, and the mechanical upper bound on the root.
5. The exact selected gap sum; the exact product is recorded as an objective, not imposed as equality.

**Omitted:** identification of a local node with the anchor having the same phase label; original-parent successor incidence; exact product equality; full determinant closure; other R28/source-shift restrictions; minimal-zero and neutral-filter hypotheses. Additional ternary trace precision must be declared, not inferred from 3-freeness.

A genuine positive least-period cycle in the declared height/criticality stratum maps into this model by using its actual anchors and local orbit windows. Overlapping windows in that genuine witness share nodes, which the model permits. Pairwise distinctness of all local nodes below is a property of the constructed adverse witness, not an imposed model requirement. Thus this extra property does not invalidate target-to-model inclusion.

## B2 statement

Fix an integer $H\ge1$ and $\theta>0$. Consider any sequence of legal parents with

```math
n=u+z,\quad 0<z<u,\quad \gcd(u,z)=1,\quad D=2^n-3^u>1,
\quad \Lambda=2^n/3^u,\quad \ell=\log\Lambda,
```

```math
u\longrightarrow\infty,\qquad 0<\ell\le1/u,
\qquad 0\le L_t\le H,\qquad
\#\{t:L_t>0\}\ge\theta u.
```

Use the canonical legal coordinates

```math
m_t=\lfloor nt/u\rfloor,\quad a_t=m_{t+1}-m_t-1,
\quad g_t=a_t+L_t-L_{t+1},\quad e_t=g_t+1,
\quad L_0=L_u=0.
```

Extend heights and gaps periodically. Let integers $k\ge1$, $\beta\ge1$ vary with the row, subject to

```math
k=o(u),\qquad k^2 3^\beta 9^k\ell\longrightarrow0.
\tag{B2.1}
```

Put $P=\sum_{t=0}^{u-1}3^{u-1-t}2^{m_t}$ and $\phi(x)=\log(1+1/(3x))$.
For every sufficiently large row in this sequence there is one positive odd integer root $r<P/D$ and two alternative TF/R0 assignments $S^-$ and $S^+$, both rooted at $r$, such that:

- Every anchor $x_t$ has one actual centered odd-step trace $(X_{t,j})_{-k\le j\le k}$ with $X_{t,0}=x_t$ and
  ```math
  2^{e_{t+j}}X_{t,j+1}=3X_{t,j}+1.
  ```
  All these nodes are positive odd integers not divisible by 3; the displayed exponent is exact.
- Every local node satisfies the same root-dependent odd-state ceiling
  ```math
  X_{t,j}<2^{L_{t+j}+1}\Lambda r.
  \tag{B2.2}
  ```
  All nodes tend to infinity uniformly, so any fixed declared positive floor can also be retained.
- Within each assignment, all $u(2k+1)$ local nodes are pairwise distinct. In particular, with $f(x)=(3x+1)/2^{v_2(3x+1)}$,
  ```math
  f(S^-)\cap S^-=\varnothing,\qquad f(S^+)\cap S^+=\varnothing.
  \tag{B2.3}
  ```
- Both assignments have the exact prescribed incoming/outgoing labels and total gap $z$, while their product costs strictly bracket the cycle demand at this same root:
  ```math
  \sum_{x\in S^-}\phi(x)>\ell>
  \sum_{x\in S^+}\phi(x).
  \tag{B2.4}
  ```

No interpolation between these discrete assignments is asserted. In particular (B2.4) supplies neither equality nor a J2 witness.

With $H,\theta,\beta$ fixed, the sufficient scale choice

```math
k=\left\lfloor(1-\eta)\log_9u\right\rfloor,
\qquad 0<\eta<1,
\tag{B2.5}
```

satisfies (B2.1). The root magnitude is $r=\Theta_H(u/\ell)$, so its bit length is $\log_2u+\log_2(1/\ell)+O_H(1)$. This is not a uniform polynomial-in-$u$ upper bound when the criticality gap is allowed to be much smaller than $1/u$.

## Proof

### 1. Centered arithmetic cylinder

Let $q_t=p_t/D$ be the positive rational periodic orbit associated with this exact word. Cyclic numerator formulas show that every $p_t$ is positive odd and nonzero modulo 3. Since $\gcd(D,6)=1$, inverses of $D$ exist at all moduli below.

Write $E_t^+(k)=\sum_{j=0}^{k-1}e_{t+j}$. The progression

```math
x_t\equiv p_tD^{-1}\pmod{Q_t},\qquad
Q_t=2^{E_t^+(k)+1}3^{k+\beta}
\tag{B2.6}
```

gives the exact next $k$ odd-to-odd exponents, including oddness of the terminal state. This is the ordinary exact binary cylinder. In the reverse direction, the prescribed inverse map is $(2^e x-1)/3$. The ternary factor makes its first $k$ iterates integral and leaves at least $\beta\ge1$ ternary digits at the deepest predecessor. These agree with the corresponding $q$-states. Thus every local state is nonzero modulo 3. An integral inverse image is odd because its numerator and divisor are odd. Positivity will follow from the real bands below.

Equivalently, the local deviation from the rational orbit is propagated by $3^j/2^{E_{t,j}}$, with signed cumulative exponent for negative $j$. This shows exactly how the binary and ternary precisions are spent. One extra declared $\beta$ digit is not a claim of matching every $v_3(q_t+1)$: exact valuation matching at a node requires its retained precision to exceed that valuation.

Put $b_t=[tz]_u$. Telescoping legality gives

```math
E_t^+(k)=nk/u+L_t-L_{t+k}+(b_t-b_{t+k})/u.
```

Consequently, when $k\le u$ and $\Lambda\le2$,

```math
Q_t\le Q:=2^{H+3}3^\beta9^k.
\tag{B2.7}
```

This is a deliberately loose bound uniform over every parent in the stratum.

### 2. Distinct real phase levels and the product-balanced scale

Set

```math
c_t=2^{L_t+b_t/u},\qquad A=\sum_t c_t^{-1},
\qquad A_0=\sum_t2^{-b_t/u}.
```

Because $\gcd(u,z)=1$, the integers $uL_t+b_t$ are distinct. Therefore the real centers $c_t R$ at any scale $R>0$ have pairwise spacing at least

```math
R(2^{1/u}-1)\ge (\log2)R/u.
\tag{B2.8}
```

They also lie uniformly below their phase ceilings: for each $t$,

```math
2^{L_t+1}\Lambda R-c_tR
\ge 2^{L_t+1}R(1-2^{-1/u}),
\tag{B2.9}
```

which is bounded below by a positive absolute constant times $R/u$ for large $u$.

The function $\Phi(R)=\sum_t\phi(c_tR)$ is continuous and strictly decreasing from infinity to zero. Let $R_*$ be its unique solution to $\Phi(R_*)=\ell$. The elementary bounds $1/(3x+1)\le\phi(x)\le1/(3x)$ give

```math
A/(3\ell)-1/3\le R_*\le A/(3\ell),
\qquad u/2^{H+1}\le A\le u.
\tag{B2.10}
```

For the lower inequality, use $c_t\ge1$ to get $\phi(c_tR)\ge c_t^{-1}/(3R+1)$. Thus $R_*=\Theta_H(u/\ell)$.

At every positive-height phase, $2^{-b_t/u}-c_t^{-1}>1/4$. Hence $A_0-A\ge\theta u/4$ and $A/A_0\le1-\theta/4$. Since

```math
P/D=\frac{\sum_t\Lambda^{t/u}2^{-b_t/u}}{3(\Lambda-1)}
\ge\frac{A_0}{3(\Lambda-1)},
```

```math
\frac{R_*}{P/D}\le
\frac{\Lambda-1}{\ell}\frac{A}{A_0}
\le1-\theta/8
\tag{B2.11}
```

for sufficiently large $u$. This provides a fixed relative margin below the mechanical root bound; it does not assert the exact parent root equation $Dr=\rho$.

Choose a root $r$ in the progression (B2.6) for phase zero nearest to $R_*$. Then $|r-R_*|\le Q/2$. By (B2.1), $Q=o(R_*/u)$, so $r>0$, $r<P/D$, and $r=\Theta_H(u/\ell)$. Also $c_0=1$.

### 3. Uniform local propagation into separated phase bands

Each prescribed local state is an affine function

```math
X_{t,j}(x)=A_{t,j}x+B_{t,j},\qquad
A_{t,j}=\frac{c_{t+j}}{c_t}\Lambda^{-j/u}.
\tag{B2.12}
```

For $|j|\le k=o(u)$, all these positive slopes and their reciprocals are bounded by constants depending only on $H$. Iterating the affine recurrences gives $B_{t,j}=O_H(k)$ uniformly: every partial slope product is bounded, and each one-step additive term has bounded magnitude.

At the real center $x=c_tr$,

```math
X_{t,j}(c_tr)-c_{t+j}r
=(\Lambda^{-j/u}-1)c_{t+j}r+B_{t,j}=O_H(k),
\tag{B2.13}
```

because $r\ell/u=\Theta_H(1)$. Choose a sufficiently small fixed $\gamma_H>0$ and let $w=\gamma_H r/u$. If $|x-c_tr|\le w$, every local node lies within $O_H(w)+O_H(k)$ of its target-phase center. Condition (B2.1) implies $k=o(r/u)$. Choose $\gamma_H$ so that these bands are narrower than one quarter of the phase separation and one quarter of the ceiling margin in (B2.8)–(B2.9). Thus different phase bands are disjoint; every node is positive, larger than $r/2$ for large $u$, and satisfies (B2.2).

Within one local window the phase labels are distinct because $2k<u$ eventually. Its nodes therefore cannot coincide. This also establishes self-distinctness of the root window without a separate root search.

### 4. Greedy all-window noncollision

Fix the root window first. For a nonroot phase $t$, choose an anchor in its arithmetic progression inside either of the intervals

```math
I_t^-=[c_tr-w,c_tr-w/2],\qquad
I_t^+=[c_tr+w/2,c_tr+w].
\tag{B2.14}
```

Each interval contains at least $w/(2Q)-1$ progression points. Construct the minus and plus assignments separately, using the same root.

For a new window, a collision with an already selected node is possible only at an equal phase label, because unequal phase bands are disjoint. A given phase label belongs to at most $2k+1$ windows, and the new window has $2k+1$ labels. Hence there are at most $(2k+1)^2$ potentially colliding pairs. Each pair forbids at most one anchor value, since its new node is an affine function of that anchor with nonzero slope. By (B2.1),

```math
\frac{w}{Qk^2}=\Theta_H\!\left(\frac1{Qk^2\ell}\right)
\longrightarrow\infty.
\tag{B2.15}
```

There is therefore an admissible noncolliding anchor at every phase. No multiplicative factor $u$ is needed in the exclusion count: the disjoint phase bands restrict collisions to the $O(k^2)$ relevant pairs.

This constructs all $u$ windows with all nodes distinct. Since $k\ge1$, each selected anchor's actual successor is one of these nodes and is not any selected anchor. This proves (B2.3). Total gap is $z$ because every anchor has its prescribed exact label.

### 5. Product bracketing without discrete attainment

For $x$ in these uniformly bounded relative bands,

```math
-\phi'(x)=\frac1{x(3x+1)}=\Theta_H(r^{-2}).
```

The root rounding changes the reference sum by

```math
|\Phi(r)-\ell|=O_H(uQ/r^2)=o(1/r).
\tag{B2.16}
```

Every one of the $u-1$ nonroot anchors in $S^-$ is at least $w/2$ below its reference center; every nonroot anchor in $S^+$ is at least $w/2$ above it. Thus each complete assignment changes the sum in the corresponding direction by at least a positive $H$-dependent constant times $uw/r^2=\gamma_H/r$. This dominates (B2.16), proving both strict inequalities in (B2.4).

All constructions and inequalities are uniform over the stated height/density stratum. This completes the author proof.

## Consequence and remaining obligation

The high assignment realizes the entire declared same-root inventory below the product demand. Any mandatory-packet lower-cost test whose eligibility conditions are all retained by TF/R0 cannot reject that root solely by requiring cost at least the demand: restricting this actual assignment to its packet supplies a cheaper feasible packet. The low assignment additionally shows that the exact objective is not separated by a global one-sided interval in this model.

The conclusion is limited to those declared inventories. A new predicate coupling different windows, a stronger actual-state ceiling, an R28 restriction, or exact discrete product information can remove the escape. Nonrejection does not imply an exact-J2 selection, and (B2.3) explicitly rules out an actual parent orbit for these selections.

A generic exclusion route is not claimed for this method-boundary result. Its useful interface is more precise: a trace-based argument must use information absent from TF/R0, or reach a depth/criticality regime not covered by (B2.1), rather than counting locally realized traces as compulsory original-parent incidence.

## Review request and next discriminator

FALC10 or another non-coauthor: check target-to-model inclusion, the centered cylinder, the $O(k^2)$ collision count, and product bracketing at one common root. Do not interpret the theorem as a P4/R28/J2 survivor. PUMA10: compare the information-loss boundary with your representation object when available. The request does not dispatch either agent.

Next own discriminator: give an explicit unbounded-diversity legal-parent subfamily covered by B2, and a bounded exact arithmetic replay. Any numerical replay will be separately preregistered before execution. No numerical cutoff, prime-determinant supply, finite-run success or independent review is claimed here.
