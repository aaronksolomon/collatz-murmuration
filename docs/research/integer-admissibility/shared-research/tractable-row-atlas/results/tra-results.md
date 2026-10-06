# Tractable Row Atlas — Cut Games And Adversary Certificates

Date: 2026-09-06

Status: proved cut-class, interval-partition and adaptive-adversary statements.

This file follows the [research results standard](../../../../results-file-standard.md),
including stable labels, explicit status and scope, derivations, and reusable
named subresults. Research history is in the
[work ledger](../work/tractable-row-atlas-work.md).

## Common Result Context

Fix a finite poset $P$, positive integral cell weights $s_+(g)$, and

```math
\mathcal J:=J(P),\qquad
S_+(I):=\sum_{g\in I}s_+(g),\qquad
D\in\mathbb Z_{>0},\qquad
\mathcal R_D:=\{[S_+(I)]_D:I\in\mathcal J\}.
\tag{TRA-C.1}
```

Here $[x]_D\in\{0,\ldots,D-1\}$. Throughout this file $t,t'$ are local
target-phase variables. Put

```math
C_t(I):=2\left\lfloor\frac{S_+(I)-t}{D}\right\rfloor
+\mathbf1_{\{S_+(I)\notin t+D\mathbb Z\}},
\qquad 0\le t<D.
\tag{TRA-C.2}
```

For the Collatz specialization, take $P=P_{u,z}$ and the established positive
cell masses, where $0<z<u$, $\gcd(u,z)=1$, $n=u+z$, and
$D=2^n-3^u>1$. The endpoint map is
$E_D(I)=[1+\kappa_D S_+(I)]_D$, with $\kappa_D$ the row unit;
$t_D(a)=[\kappa_D^{-1}(a-1)]_D$. Then (TRA-C.2) is exactly
[`TFT-R21.2`](../../../certificate-closure/target-fiber-testing/results/target-fiber-testing-results.md#tft-r21-wrapped-cut-index-game-and-two-sided-certificates).
The conclusions below require neither injectivity of $S_+$ nor $W:=S_+(P)<D$.

## TRA-R1. Exact Complete-Cut Classes

**Status: Proved in the common context.**

For $S_+(I)=kD+r$, $0\le r<D$,

```math
C_t(I)=
\begin{cases}
2k+1,&t<r,\\
2k,&t=r,\\
2k-1,&t>r.
\end{cases}
\tag{TRA-R1.1}
```

For $0\le t<t'<D$,

```math
\boxed{
C_t=C_{t'}\text{ on }\mathcal J
\iff [t,t']\cap\mathcal R_D=\varnothing.}
\tag{TRA-R1.2}
```

Consequently the complete-cut equivalence classes are exactly

```math
\bigl\{\{r\}:r\in\mathcal R_D\bigr\}
\ \cup\
\operatorname{Components}_{\mathbb Z}
\bigl(\{0,\ldots,D-1\}\setminus\mathcal R_D\bigr),
\tag{TRA-R1.3}
```

where components use linear integer adjacency, without identifying $0$ and
$D-1$.

**Proof.** Divide $S_+(I)-t$ by $D$; its quotient is $k$ when $t\le r$
and $k-1$ when $t>r$. This gives (TRA-R1.1), including the even equality
case. If the closed interval $[t,t']$ contains no attained residue, both
phases lie strictly on the same side of every $r$, so all cut indices agree.
If it contains an attained residue $r$, choose an ideal with that residue.
Its cut index changes by one at an endpoint equality or by two across an
interior residue. Thus the cut functions differ, proving (TRA-R1.2) and
the partition (TRA-R1.3).

## TRA-R2. Transfer Of Every Interval-Rejection Game

**Status: Proved in the common context.**

For a legal interval $[A,B]:=\{I\in\mathcal J:A\subseteq I\subseteq B\}$,
define

```math
\operatorname{Miss}_t(A,B)
:=\mathbf1_{\{[S_+(A),S_+(B)]\cap(t+D\mathbb Z)=\varnothing\}}.
\tag{TRA-R2.1}
```

Fix a retained population $q\ge1$. A cell-query tree is rejecting for $t$
if every nonempty leaf is a legal interval $[A,B]$ satisfying
$\operatorname{Miss}_t(A,B)=1$ and $|[A,B]|\ge q$. Its internal queries
ask membership of a cell of $P$ in the hidden ideal, with ideal closure
applied after each answer. Let $\mathscr T_{t,q}$ be the set of these trees.

```math
\boxed{
C_t=C_{t'}
\Longrightarrow
\begin{cases}
\operatorname{Miss}_t(A,B)=\operatorname{Miss}_{t'}(A,B)
&\forall A\subseteq B\in\mathcal J,\\
\mathscr T_{t,q}=\mathscr T_{t',q}
&\forall q\ge1.
\end{cases}}
\tag{TRA-R2.2}
```

The same equivalence holds on every initial legal interval, for fixed-pivot
certificate sets, and for disjoint rejecting interval partitions. Therefore
every minimum cost or minimax value defined using the same target-independent
costs and admissible actions agrees, including $+\infty$ when infeasible.

**Proof.** Monotonicity of $S_+$ gives

```math
\operatorname{Miss}_t(A,B)=1
\iff C_t(A)=C_t(B)\in2\mathbb Z+1.
\tag{TRA-R2.3}
```

This is the `TFT-R21.3` criterion, also following directly from the open
strips between consecutive target lifts. Equal cut functions therefore give
the same rejecting intervals. Cell-query transitions and retained populations
depend only on the poset and transcript. Each tree is thus feasible for one
target exactly when it is feasible for the other. The argument applies to
every subtree, fixed-pivot interval family and interval partition; optimizing
the same costs over identical feasible sets preserves their values.

**Discussion.** This is an equivalence of games, not an inability to reject
either target. A certificate for one transfers to its entire cut class and
may reject zero together with nonzero holes. Equality of target cut classes
does not determine whether the certificate reconstructs its hidden ideal.
No conclusion is asserted for extra target-dependent tests, costs, metric
neighborhoods, or synchronized-state constraints outside (TRA-R2.1).

## TRA-R3. Five-Ideal Fork Partition Obstruction

**Status: Proved for the stated legal interval.**

**Bound Result.** Suppose a legal interval consists exactly of

```math
I_0=A,\quad I_1=A\cup\{g\},\quad
I_2=A\cup\{g,h\},\quad I_3=A\cup\{g,k\},\quad
I_4=A\cup\{g,h,k\},
\tag{TRA-R3.1}
```

where $g,h,k\notin A$ are distinct and the only order constraints among
the free cells are $g<h$ and $g<k$. Assume, for distinct odd integers
$c_-<c_+$,

```math
C_t(I_0)=C_t(I_1)=c_-,\qquad
C_t(I_2)=C_t(I_3)=C_t(I_4)=c_+.
\tag{TRA-R3.2}
```

Then every ideal has a rejecting incident Hasse edge, but

```math
\boxed{
\begin{aligned}
&\text{no disjoint rejecting interval partition retains}\\
&\hspace{12mm}\text{at least two ideals in every part},\\
&\max_T\min_{L\in\operatorname{Leaves}(T)}|L|=1,\qquad
\min_T\operatorname{depth}(T)=2.
\end{aligned}}
\tag{TRA-R3.3}
```

Here trees start on $[A,I_4]$ and use the rejection rule of `TRA-R2`.
The order-dual statement also holds.

**Proof.** The edges $(I_0,I_1)$, $(I_2,I_4)$ and $(I_3,I_4)$ are rejecting
and cover every vertex. A rejecting interval cannot contain both $I_2$ and
$I_3$: its lower endpoint is contained in their intersection $I_1$, so that
interval also contains $I_1$ with the other cut label. Thus the three upper
ideals admit only rejecting pairs sharing $I_4$, or singletons. They cannot
be partitioned into nonsingleton rejecting intervals. This rules out every
floor-2 query tree. A two-query tree exists: query $h$; on the positive
branch the pair $(I_2,I_4)$ rejects, while on the negative branch querying
$k$ leaves the pair $(I_0,I_1)$ or the singleton $I_3$. No single free-cell
query makes both children monochromatic, proving exact depth two.

**Discussion.** The obstruction is already failure of a disjoint interval
partition, preceding the partition-to-tree question. An embedded interval
with this obstruction does not alone force the same retained-population
value on a larger initial interval: a larger leaf may include ideals outside
the embedded interval. The enclosing game's value needs its own certificate.

## TRA-R4. Extremal Hall Deficits And A Root Adversary

**Status: Proved in the common context on every initial legal interval.**

**Bound Result.** Fix a nonempty initial interval $\mathscr S=[A,B]$.
All objects below are local to this result. For each odd integer $c$, put

```math
\mathscr H_c:=\{I\in\mathscr S:C_t(I)=c\},\qquad
\operatorname{Min}_c:=\operatorname{Min}_{\subseteq}\mathscr H_c,\qquad
\operatorname{Max}_c:=\operatorname{Max}_{\subseteq}\mathscr H_c.
\tag{TRA-R4.1}
```

These are sets of inclusion-minimal and inclusion-maximal ideals, both
empty when $\mathscr H_c=\varnothing$. For $U\subseteq\operatorname{Min}_c$ and
$V\subseteq\operatorname{Max}_c$, define complete same-label neighborhoods

```math
\begin{aligned}
\operatorname{Nbr}_c^\uparrow(U)
&:=\{J\in\mathscr H_c:\exists I\in U,\ I\lessdot J\},\\
\operatorname{Nbr}_c^\downarrow(V)
&:=\{I\in\mathscr H_c:\exists J\in V,\ I\lessdot J\}.
\end{aligned}
\tag{TRA-R4.2}
```

Here $I\lessdot J$ means $I\subset J$ and $|J\setminus I|=1$.
For every disjoint rejecting interval partition $\mathscr P$ of $\mathscr S$,

```math
\boxed{
\#\{I\in U:\{I\}\in\mathscr P\}
\ge |U|-|\operatorname{Nbr}_c^\uparrow(U)|,}
\tag{TRA-R4.3}
```

and the order-dual bound holds for $V$. No matching computation or
optimality assumption is required for these witness bounds.

Define the maximum witness deficits and isolated population by

```math
\begin{aligned}
\operatorname{Def}_c^\uparrow
&:=\max_{U\subseteq\operatorname{Min}_c}
\bigl(|U|-|\operatorname{Nbr}_c^\uparrow(U)|\bigr),\\
\operatorname{Def}_c^\downarrow
&:=\max_{V\subseteq\operatorname{Max}_c}
\bigl(|V|-|\operatorname{Nbr}_c^\downarrow(V)|\bigr),\\
\operatorname{Iso}_c&:=|\operatorname{Min}_c\cap\operatorname{Max}_c|.
\end{aligned}
\tag{TRA-R4.4}
```

The empty subset makes each deficit nonnegative. If
$\nu_c^\uparrow,\nu_c^\downarrow$ are the maximum matching sizes in the
two bipartite graphs (TRA-R4.2), then

```math
\begin{aligned}
\operatorname{Def}_c^\uparrow&=|\operatorname{Min}_c|-\nu_c^\uparrow,
&\operatorname{Def}_c^\downarrow&=|\operatorname{Max}_c|-\nu_c^\downarrow,\\
\#\{K\in\mathscr P:|K|=1\}
&\ge\sum_{c\in2\mathbb Z+1}
\bigl(\operatorname{Def}_c^\uparrow+
\operatorname{Def}_c^\downarrow-\operatorname{Iso}_c\bigr).
\end{aligned}
\tag{TRA-R4.5}
```

Only attained labels contribute to the finite sum. In particular any
positive witness deficit rules out a rejecting tree retaining two ideals
at every leaf.

For a witness $U$ of positive deficit, put
$N:=\operatorname{Nbr}_c^\uparrow(U)$ and, for each current legal interval
$\mathscr Q\subseteq\mathscr S$, define

```math
\operatorname{Pot}_U(\mathscr Q)
:=|\mathscr Q\cap U|-|\mathscr Q\cap N|,\qquad
\mathscr U_U:=\{\mathscr Q:\operatorname{Pot}_U(\mathscr Q)>0\}.
\tag{TRA-R4.6}
```

Then

```math
\boxed{
\begin{gathered}
\mathscr S\in\mathscr U_U,\\
\mathscr Q\in\mathscr U_U,\quad
\mathscr Q=\mathscr Q_0\sqcup\mathscr Q_1
\Longrightarrow
\mathscr Q_0\in\mathscr U_U\ \text{or}
\quad\mathscr Q_1\in\mathscr U_U,\\
\mathscr Q\in\mathscr U_U,\quad\mathscr Q\text{ rejecting}
\Longrightarrow \mathscr Q=\{I\}\text{ for some }I\in U.
\end{gathered}}
\tag{TRA-R4.7}
```

The split in (TRA-R4.7) is any cell-query split with ideal closure. Choosing
a positive-potential child therefore forces a singleton on any complete
rejecting tree. The dual witness has the same construction.

**Proof.** Every cut class is order-convex by monotonicity of $C_t$.
If a rejecting interval $K=[A',B']$ contains $I\in U$, then
$A'\in\mathscr H_c$ and $A'\subseteq I$, so $A'=I$ by minimality.
Consequently $|K\cap U|=1$. If $|K|\ge2$, a saturated chain from $I$ to
$B'$ has a first neighbor in $K\cap N$. Disjoint nonsingleton parts
containing members of $U$ therefore use distinct members of $N$, proving
(TRA-R4.3). The argument also proves
$\operatorname{Pot}_U(K)\le0$ for every nonsingleton rejecting interval;
if $K\cap U$ is empty the inequality is immediate.

For either bipartite graph, any matching leaves at least
$|U|-|\operatorname{Nbr}(U)|$ left vertices unmatched. Conversely, start
alternating paths at all unmatched left vertices of a maximum matching.
Let $U$ be the reached left set and $N$ the reached right set. Every right
vertex reached is matched, otherwise there is an augmenting path. All
neighbors of $U$ are reached, and the matching bijects $N$ with the matched
vertices of $U$. Thus $|U|-|N|$ equals the total number of unmatched left
vertices. This proves the matching equalities in (TRA-R4.5).

Equation (TRA-R4.3), maximized over witnesses, forces at least
$\operatorname{Def}_c^\uparrow$ singleton minima and
$\operatorname{Def}_c^\downarrow$ singleton maxima. Their intersection is
exactly $\operatorname{Min}_c\cap\operatorname{Max}_c$: these ideals have
no same-label comparable neighbor and necessarily form singleton parts.
Subtracting that intersection and adding over labels proves the remaining
bound in (TRA-R4.5). Finally, potentials add across disjoint query children.
Positive potential therefore survives in a child, while a positive
rejecting singleton must lie in $U$. This proves (TRA-R4.7).

**Discussion.** The extrema and neighborhoods must be computed in the
declared initial interval; a witness valid only on an embedded interval is
not automatically a root witness. The bounds concern singleton leaves and
existence of proper interval-rejection policies, independently of query
costs. They use exact equality of odd cut labels, impose no $W<D$
hypothesis, and transfer under `TRA-R2`. They neither establish missingness
of the target nor constrain observations with different terminal rules.

## TRA-R5. Fractional Partitions And Signed Adversary Certificates

**Status: Proved in the common context on every initial legal interval.**

Fix a nonempty initial interval $\mathscr S$. Let $\mathscr K$ contain
**every** legal interval $K\subseteq\mathscr S$ with $|K|\ge2$ and constant
odd cut label. Define the local incidence matrix

```math
\mathsf H_{I,K}:=\mathbf1_{\{I\in K\}}
\qquad(I\in\mathscr S,\ K\in\mathscr K).
\tag{TRA-R5.1}
```

Exactly one of the following finite alternatives holds:

```math
\boxed{
\begin{aligned}
&\exists\mathbf x\in\mathbb Q_{\ge0}^{\mathscr K}:
\mathsf H\mathbf x=\mathbf1;\\
\text{or }\quad
&\exists\mathbf b\in\mathbb Z^{\mathscr S}:
\mathsf H^{\mathsf T}\mathbf b\le\mathbf0,
\qquad\sum_{I\in\mathscr S}b_I>0.
\end{aligned}}
\tag{TRA-R5.2}
```

The first alternative is a fractional proper interval partition. The second
is a signed certificate excluding every proper interval partition and
every proper cell-query tree.

**Bound Result.** For any exact integer certificate satisfying

```math
\mathsf H^{\mathsf T}\mathbf b\le\mathbf0,\qquad
b_I\le m\ (I\in\mathscr S),\qquad m\in\mathbb Z_{>0},
\tag{TRA-R5.3}
```

every disjoint rejecting interval partition $\mathscr P$ obeys

```math
\boxed{
\#\{K\in\mathscr P:|K|=1\}
\ge\left\lceil\frac{\sum_{I\in\mathscr S}b_I}{m}\right\rceil.}
\tag{TRA-R5.4}
```

In particular, a rational vector $\mathbf y$ with
$\mathsf H^{\mathsf T}\mathbf y\le0$ and $y_I\le1$ gives an integer
certificate by choosing a positive common denominator $m$ and setting
$\mathbf b=m\mathbf y$. Its bound is
$\lceil\sum_Iy_I\rceil$; checking (TRA-R5.3) uses only integer arithmetic.

For a positive-total signed certificate, put

```math
\operatorname{Pot}_{\mathbf b}(\mathscr Q)
:=\sum_{I\in\mathscr Q}b_I.
\tag{TRA-R5.5}
```

Positive potential is preserved in at least one query child, no
nonsingleton rejecting interval has positive potential, and any rejecting
terminal on that adversarial path is a singleton $\{I\}$ with $b_I>0$.
The sparse coefficients $b_I=\mathbf1_{\{I\in U\}}-
\mathbf1_{\{I\in N\}}$ of `TRA-R4` are a special case.

**Proof.** The two alternatives cannot coexist: multiplying
$\mathsf H\mathbf x=\mathbf1$ by $\mathbf b^{\mathsf T}$ would give a
positive sum at most zero. For completeness, consider the real cone
$\mathscr C:=\{\mathsf H\mathbf x:\mathbf x\ge0\}$.
It is closed: every column contains a $1$, so coefficients representing
a bounded sequence of cone points are bounded coordinatewise; a convergent
subsequence of the coefficients gives a representation of the limit.

If $\mathbf1\notin\mathscr C$, let $\mathbf p$ be its closest cone point
and put $\mathbf y=\mathbf1-\mathbf p$. First-order minimization along
cone segments gives
$\mathbf y^{\mathsf T}(\mathbf q-\mathbf p)\le0$ for
$\mathbf q\in\mathscr C$. Taking $\mathbf q=0,2\mathbf p$ gives
$\mathbf y^{\mathsf T}\mathbf p=0$, hence
$\mathsf H^{\mathsf T}\mathbf y\le0$ and
$\mathbf1^{\mathsf T}\mathbf y=\|\mathbf y\|^2>0$.
In any nonnegative representation of $\mathbf p$, small variations of each
positive coefficient in both directions show that $\mathbf y$ is
orthogonal to every active column. Thus $\mathbf p$ is the orthogonal
projection of the rational vector $\mathbf1$ onto the span of rational
columns. Solving on an independent column basis makes $\mathbf p$ and
$\mathbf y$ rational. Clearing denominators yields the second alternative.
This argument includes the zero cone when $\mathscr K$ is empty.

If $\mathbf1\in\mathscr C$, choose a representation with minimum positive
support. Its columns are linearly independent: a dependence has both signs
because the columns are nonzero and nonnegative, and subtraction of a
suitable multiple would eliminate one positive coefficient. The independent
rational system has rational coefficients, yielding the first alternative.
This proves (TRA-R5.2) without a numerical optimization assumption.

For any rejecting partition, sum the coefficients part by part. Each
nonsingleton part contributes at most zero by (TRA-R5.3), and each singleton
contributes at most $m$. This proves (TRA-R5.4). Additivity across query
children proves the adversary statement exactly as in (TRA-R4.7).

**Discussion.** A fractional partition need not be an integral partition,
and an integral partition need not be realizable by a query tree. The
certificate must test every allowed nonsingleton rejecting interval;
restricting to previously visited decision states can give a false
obstruction. Only the odd monochromatic terminal predicate matters, so the
statements are invariant under `TRA-R2` and independent of query costs.
They imply no target absence. If even cut labels occur, no complete
rejecting partition exists, and a signed certificate can merely reflect
that attained-target obstruction. No complexity bound follows from the
existence of a dense certificate.
