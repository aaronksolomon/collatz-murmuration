# OTTER12/02 — fixed-depth selected integer capacity does not fire on the absorbed row controls

Private analytic helper note for the existing OTTER12 lineage. No identity
claim, remote write, numerical experiment, or scan. Parent owns integration.
This is an author-derived projection theorem; independent parent review is
pending.

## 1. Exact object and source comparison

The object here is the harmonic capacity of **integer candidates** for a
selected phase. It retains the actual integer progression, an exact finite
incoming exponent-one block, the outgoing exponent-one edge, the outgoing
third-shell bit, a prescribed state floor, and a finite strong-low window.
It does not assert that all candidates belong to one periodic orbit.

The result is a narrow extension of prior capacity accommodation, not a new
general countermodel to the common hard problem.

| Source | Frozen blob / role |
|---|---|
| IBEX12/03, I8 | `8f111f8a1e24c02db0dde28f04bbb29214bf94a4`; read directly at main `38ed6542d920da5cf3491934abb97353c07161bc`. A fixed progression meets every open logarithmic mantissa interval at arbitrarily large scales. |
| IBEX12/06, I13 | `290f04a33b94879a7326991dac46124d7320fee5`; exact third-shell increment bounds at X>=33. |
| KITE12/17, HSO24 | `187eefb336da639ad792a2b699290708b519cfb5`; fixed odd a>=9 fully absorbed rows with declared G=1, bounded positive total drift and R=Theta(u), on which the untyped low harmonic capacity already grows logarithmically. |
| OAK02/05, M14--M15 | `3709d77e94faccd2070eacf4ff546f00c4952a59` at main `587841f51a82d4246abd8830dcafcf65350bf2b6`; fixed-root corridor reciprocal capacity, conditionally audited in `otter12-oak-harmonic-independent-audit.md`. |
| OTTER12/02, SCL | Same actual selected packet has low harmonic mass >H/49 for a>=6 and >H/13 for a>=7; `otter12-02-selected-tail-independent-audit.md`. |

IBEX I8 already contains the geometric-interval mechanism used below. The
additional calculation quantifies its reciprocal mass and verifies that it
survives the exact local labels used in the SCL/depth capacity projection.
KITE HSO24 already establishes the broad fully absorbed scalar-accommodation
boundary. The contribution below is restricted to the previously unchecked
third-shell and finite-past filters.

OAK M14 has an essentially different scale premise: its packet lies in
$2^h x/\Lambda<X<2^{h+1}\Lambda x$, a corridor of bounded multiplicative
width, so its logarithmic integral is $\log(2\Lambda^2)$. Here the candidate
window extends from a fixed floor to a quantity proportional to R. Its
multiplicative width grows with R. Consequently this result neither negates
OAK's fixed-corridor upper bound nor establishes accommodation for its
same-root, fixed-height packet.

## 2. Candidate set with all local labels explicit

Fix integers
~~~math
G\ge1,\qquad k\ge1,\qquad K\ge257,
~~~
and a real constant $c>0$. They are fixed throughout the limit $R\to\infty$.
Set
~~~math
M=4\,3^kG,\qquad
F_k=(3/2)^k(K+1)-1,\qquad
L_R=(4R-1)/5.
\tag{CB1}
~~~
For a positive integer x, put
~~~math
T_1(x)=(3x+1)/2.
~~~
Let $\mathcal C_{G,k,K,c}(R)$ be the set of integers satisfying
~~~math
x\equiv-1\pmod M,\quad x\ge F_k,\quad
x\le\min(cR,L_R),
\tag{CB2}
~~~
and the exact selected-bit equation
~~~math
\lfloor3\log_2 T_1(x)\rfloor-\lfloor3\log_2x\rfloor=2.
\tag{CB3}
~~~
The candidate harmonic capacity is
~~~math
\mathcal H_{G,k,K,c}(R)
=\sum_{x\in\mathcal C_{G,k,K,c}(R)}\frac1x.
\tag{CB4}
~~~

For an outgoing exponent-one phase, CB3 is precisely the third-shell
selection $d^{(3)}=1$. Since k>=1, CB2 also gives an incoming exponent-one
edge, so this is the same local exact-(1,1) type as the SCL packet, augmented
by k prescribed incoming ones. The strong-low label is included explicitly.

### Exact finite genealogy and the state floor

Write $x+1=Mh$, h a positive integer. Define the k predecessors by
~~~math
X_{-r}+1=(2/3)^r(x+1)
=2^{r+2}3^{k-r}Gh,\qquad 0\le r\le k,
\tag{CB5}
~~~
and set
~~~math
X_1+1=(3/2)(x+1)=2\,3^{k+1}Gh.
~~~
Every one of these states is a positive odd integer congruent to -1 modulo
2G. Every edge from $X_{-k}$ to $X_1$ satisfies
~~~math
2X_{j+1}=3X_j+1.
~~~
Its exponent is exactly one because the successor is odd. These local states
are strictly increasing. By $x\ge F_k$, their oldest state satisfies
~~~math
X_{-k}=(2/3)^k(x+1)-1\ge K,
~~~
so every local state satisfies the prescribed floor.

This establishes the finite block on each candidate, not a fractional
predecessor or a congruence-only approximation to the local recurrence.
It establishes at least k incoming ones, not maximal incoming run length k:
no boundary exponent different from one is imposed.

The parameter G is a retained common shifted divisor. The local construction
does not establish that G is the exact shifted gcd of a completed cycle.
For actual-cycle applications G is odd; allowing all positive integers G in
this local lemma causes no difficulty and does not enlarge its claimed
global scope.

## 3. A uniform interval safely inside the selected third-shell bit

For every integer j define
~~~math
A_j=2^{j+1/4},\qquad B_j=2^{j+3/10}.
\tag{CB6}
~~~
Suppose $x\in[A_j,B_j]$ and x>=33. Then
~~~math
3\log_2x=3j+y,\qquad 3/4\le y\le9/10.
~~~
IBEX I13's elementary inequalities give
~~~math
\frac74<
3\log_2\frac{3x+1}{2x}
<\frac95.
~~~
For completeness, the lower bound uses
$3^{12}=531441>524288=2^{19}$. For the upper bound,
$(3x+1)/(2x)\le50/33<2^{3/5}$, since
$50^5=312500000<313083144=8\cdot33^5$.
These are analytic integer inequalities, not numerical experiments.

Thus, on the whole closed band,
~~~math
\frac52<
y+3\log_2\frac{3x+1}{2x}
<\frac{27}{10}.
~~~
The initial floor is 3j and the outgoing floor is 3j+2. Therefore CB3 holds
throughout every band above 33. There is ample distance from both shell
boundaries; no limiting replacement of the $+1$ term is used.

## 4. Harmonic mass per band

For an arbitrary closed interval [A,B] and a fixed residue class modulo M,
the number N of progression points satisfies
~~~math
N\ge(B-A)/M-1.
~~~
Consequently the points $x\equiv-1\pmod M$ in $[A_j,B_j]$ satisfy
~~~math
\sum\frac1x
\ge\frac{N}{B_j}
\ge\frac{1-2^{-1/20}}M-\frac1{B_j}.
\tag{CB7}
~~~
Put $\eta=1-2^{-1/20}>0$. Once $B_j\ge2M/\eta$, this is at least
$\eta/(2M)$.

The bands for different integer j are disjoint, because
$j+3/10<j+1+1/4$.

Let $c_0=\min(c,3/4)>0$. For R>=4,
~~~math
c_0R\le3R/4\le(4R-1)/5=L_R.
~~~
Choose a fixed integer j_0 large enough that, for all j>=j_0,
~~~math
A_j\ge\max(33,F_k),\qquad B_j\ge2M/\eta.
~~~
Every progression point in such a band with $B_j\le c_0R$ belongs to
$\mathcal C_{G,k,K,c}(R)$. Hence
~~~math
\boxed{
\mathcal H_{G,k,K,c}(R)
\ge
\frac{\eta}{2M}
\max\!\left(
0,\ \left\lfloor\log_2(c_0R)-\frac3{10}\right\rfloor-j_0+1
\right).
}
\tag{CB8}
~~~
In particular, for fixed G,k,K,c,
~~~math
\mathcal H_{G,k,K,c}(R)
\ge\frac{\eta}{2M}\log_2R-O_{G,k,K,c}(1)
\longrightarrow\infty.
\tag{CB9}
~~~

The lower bound uses only a subset of the selected progression. It is not an
equidistribution claim, does not use typical residues, and does not replace
integer states by a density integral.

The same conclusion holds for the shifted reciprocal capacity
$\sum1/(x+1)$ and the log-closure capacity
$\sum\log(1+1/(3x))$, because x>=K gives the pointwise comparisons
~~~math
\frac1{x+1}\ge\frac{K}{K+1}\frac1x,\qquad
\log\left(1+\frac1{3x}\right)
\ge\frac1{3x+1}
\ge\frac1{3+1/K}\frac1x.
~~~
No separate budget is being added by these equivalent weights.

## 5. What this proves on the KITE17 row controls

Use the HSO24 family only as a row/resource control. For fixed odd a>=9 it
has infinitely many rows with
~~~math
Q=2^a-1\mid D,\qquad G=1
\quad\hbox{in the declared modular relaxation},
~~~
~~~math
\tau=\log_2\Lambda\in[\tau_1,\tau_2]\subset(0,1),\qquad
R=\frac1{3(2^{\tau/u}-1)}=\Theta(u).
~~~
No integer periodic realization of G=1 is inferred.

For each fixed depth k, the CB9 capacity diverges on these rows, whereas a
fixed scalar demand
~~~math
\delta_k\,u/R
~~~
remains bounded. Therefore, for any fixed finite family of such depths and
fixed floors/windows, eventually every separate necessary inequality
~~~math
\mathcal H_{1,k,K,c}(R)\ge\delta_k\,u/R
\tag{CB10}
~~~
is nonfiring: its left side exceeds its required right side.

This also addresses any uniformly bounded demand in the same scalar
projection, rather than only the displayed normalization. In particular,
if an actual-cycle projection retains the exact closure mass
$W=\log\Lambda=\tau\log2$ and the global floor K, then
~~~math
3W<H\le(3+1/K)W,
~~~
by the same pointwise logarithm inequalities. Thus a fixed fraction of H or
W is bounded on these row controls as well. The statement is still only
about the corresponding candidate capacity; it does not supply the actual
mass-carrying packet.

The finite family has a common eventual threshold because there are only
finitely many fixed capacities. Their arithmetic classes can be nested and
their candidate states reused. This proof makes no claim that all capacity
demands can be assigned disjoint states or simultaneously realized as phases
of a single cycle.

If the scalar relaxation also imposes merely a positive linear upper bound
$\theta u$ on the number of candidates, with fixed theta>0, the same
divergence persists: restrict the proof to
$x\le\min(c_0R,M\theta u/2)$. This cutoff is still Theta(u), while for
large u the number of progression points below it is at most theta u.
This observation does not enforce simultaneous phase assignments or any
sublinear packet-count constraint.

## 6. Exact boundary and actionable missing implication

The following are retained:

- distinct positive integer candidate values;
- the actual progression modulo $4\,3^kG$;
- k exact incoming exponent-one steps and an exact outgoing exponent-one step;
- the outgoing third-shell selected bit, with the $+1$ term retained;
- the prescribed floor at every state of the finite local block;
- and the finite strong-low window.

The following are not supplied:

- a single least-period closed positive integer cycle;
- one legal global height field or canonical phase assignment;
- exact global shifted gcd G;
- placement of all candidates in the same row word;
- a maximal-run boundary or a specified exponent at the remote left endpoint;
- disjoint simultaneous realizations of several selected weighted packets;
- a common-root fixed-height corridor of the OAK type;
- endpoint zero-fiber membership, QNF target attainment, or compatibility
  with the primitive quotient-mechanical unit-target condition.

There is no fixed-FR countermodel here. The KITE controls have total drift
tau bounded below by a positive constant, so u*tau grows; they do not satisfy
the fixed-FR small-total-drift condition $u\log_2\Lambda<1/4$.

Nor is CB9 uniform when k, G, K, or the lower-to-upper scale ratio varies
with u. For example M contains $3^kG$, and j_0 grows with the prescribed
past and floor. A depth or modulus forced to grow with the row can invalidate
the fixed-parameter accommodation; it requires its own quantitative proof.
An unbounded family of depths is not covered by the finite-family argument.

Thus the precise negative result is:

> SCL/depth necessary inequalities that retain only these fixed-depth
> candidate harmonic capacities cannot eliminate the KITE17 fully absorbed
> resource rows. A successful further transfer must retain an additional
> coupling not present in this projection, or force a growing depth/modulus
> or a genuinely narrow common corridor.

This is a restriction of a proposed discriminator's scope, not a proof of
global feasibility. IBEX I8 and KITE HSO24 receive priority for the underlying
capacity mechanism and broad accommodation; CB5--CB9 verify persistence under
the exact additional selected local labels.

