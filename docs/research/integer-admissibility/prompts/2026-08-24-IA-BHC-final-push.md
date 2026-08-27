# IA/BHC Final Boundary Push

Date: 2026-08-24

Status: prepared for direct GPT Pro submission; not submitted

Baseline supplied with this prompt:
[`IA State Packet 13.4`](../state-packets/ia-state-packet-13.4.md), a live
task-neutral WIP theorem packet. Use its status labels and established symbols
literally. The exact post-packet delta below supersedes any older boundary in
the packet. Do not assume repository access or prior conversation.

## Problem And Strategic Concern

For

```math
n=u+z,qquad 0<z<u,qquad \gcd(u,z)=1,qquad
D=2^n-3^u>1,
```

a positive cycle would give a canonical legal rooted word $w$ of weight $u$
with $D\mid\rho(w)$. The accumulated theory repeatedly shows that bounded,
target-blind, local, or ordinary-closure summaries erase the distinguished
zero information.

Our concern is that the present boundary program no longer follows the
inverse-Occam heuristic: after many simple reductions have failed, it still
seeks a smallest boundary state. The expected survivor may instead require
row-scale support, simultaneous cyclic compatibility, and genuinely growing
state complexity. Treat compactness as something to prove, not an expected
property; an exact complexity lower bound or no-go theorem is a successful
outcome.

Before switching to that global-complexity program, we want one final rigorous
push on the Borel--Hall/categorical direction: either obtain a meaningful
zero-facing constraint beyond ordinary character and closure, or delimit the
natural filtered route sharply enough to freeze it.

## Exact Post-Packet Delta

### 1. Affine-quiver closure is exhausted

Let

```math
k_{\mathrm{leg}}:=2+\left\lfloor\frac uz\right\rfloor,
\qquad
\operatorname{Wall}_{u,z}:=u+k_{\mathrm{leg}}+1.
```

Over an algebraically closed characteristic-zero field,
$\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}})$ is the finite-support
representation category of $0\to1\to2\to\cdots$. With
$\operatorname{Int}[p,q]$ the interval indecomposable, the extension/Karoubi
closure of the legal Pascal generators is exactly

```math
\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}
=\operatorname{add}\left\{
\operatorname{Int}[\ell_-,\ell_+]:
\begin{array}{c}
k_{\mathrm{leg}}\le\ell_-\le\ell_+\le n-1,\\
\ell_-+\ell_+\ge\operatorname{Wall}_{u,z},\\
(\ell_-,\ell_+)\ne(n-1,n-1)
\end{array}\right\}.
```

Off $(u,z)=(3,2)$,

```math
\operatorname{thick}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
=D^b(\operatorname{Rep}_{[k_{\mathrm{leg}},n-1]}(B^{\mathrm{aff}})),
```

and the ordinary relative quotient is

```math
D^b(\operatorname{Rep}_{[0,n-1]}(B^{\mathrm{aff}}))
\big/
\operatorname{thick}(\operatorname{Gen}^{\mathrm{leg}}_{u,z})
\simeq
D^b(\operatorname{Rep}_{[0,k_{\mathrm{leg}}-1]}(B^{\mathrm{aff}})).
```

Thus the near-critical quotient retains only weights $0,1,2$.

For a hypothetical full-$D$ zero, decompose the positive carry object into
physical-phase blocks

```math
\begin{aligned}
r_j(w)&:=\#\{i>j:w_i=1\},\\
\operatorname{CarBlk}_w(j)
&:=\operatorname{PasRep}_{j-u+r_j(w),r_j(w)}^{
\oplus c_j^{\mathrm{orb}}},\\
\operatorname{CarBlk}_w(j)
&\cong
\bigoplus_{0\le\iota\le\lfloor r_j(w)/2\rfloor}
\operatorname{Int}[j+\iota,j+r_j(w)-\iota]^{
\oplus c_j^{\mathrm{orb}}
(\binom{r_j(w)}{\iota}-\binom{r_j(w)}{\iota-1})},
\end{aligned}
```

where $\binom r{-1}:=0$ and $c_j^{\mathrm{orb}}>0$ is the zero-fiber carry
coefficient. Then

```math
\operatorname{CarObj}_w
=\operatorname{Bd}^{-}_w\oplus\operatorname{Mid}_w
\oplus\operatorname{Bd}^{+}_w,
```

where

```math
\operatorname{Bd}^{-}_w
=\bigoplus_{j=0}^{k_{\mathrm{leg}}+1}\operatorname{CarBlk}_w(j),
\qquad
\operatorname{Bd}^{+}_w=\operatorname{CarBlk}_w(n-1),
```

and

```math
\operatorname{Mid}_w
=\bigoplus_{j=k_{\mathrm{leg}}+2}^{n-2}
\operatorname{CarBlk}_w(j)
\in\operatorname{ExtKar}^{\mathrm{leg}}_{u,z}.
```

The raw $\operatorname{CarObj}_w$ is nevertheless outside the legal Serre and
thick closures because its weight-zero space is nonzero. This obstruction is
already visible in its character. Hence neither the raw carry, ordinary Hall
wedge, nor ordinary derived quotient is a new zero separator. Any continuation
must supply a separately justified filtered or relative boundary source.

### 2. Exact seam traces become unbounded

For a right temporal block word $V$ of length $N$ and weight $U$, define

```math
\operatorname{Def}_x(V):=\rho(V)-x(2^N-3^U),
```

and let $\operatorname{BackTrace}_h(x)$ contain
$-\operatorname{Def}_x(V)/3^U$ for every legal word in the typed height
channel for which $3^U\mid\operatorname{Def}_x(V)$.

For every two-phase suffix with increments $a_s,a_{s+1}\in\{0,1\}$ and
endpoint heights $(h,0)$, the legal interior heights $L_{s+1}=6q$ give

```math
V_q=1\,0^{a_s+h-6q}\,1\,0^{a_{s+1}+6q},
\qquad
\rho(V_q)=3+2^{1+a_s+h-6q}.
```

Since $2^6\equiv1\pmod9$, for the corresponding target class

```math
\boxed{
|\operatorname{BackTrace}_h(x)|
\ge
\left\lfloor\frac{h+a_s}{6}\right\rfloor+1.}
```

The positive coprime family
$(n,u,z)=(2H+5,H+3,H+2)$ embeds these as globally attainable seams with
$h=H$. At $(15,8,7)$,

```math
\{209,223\}\subseteq\operatorname{BackTrace}_5(4).
```

This proves that universal singleton and height-independent bounded trace
models are false. Cycle-activated target compatibility and simultaneous
multiseam coherence remain open.

## Most Recent Computations

These are finite probe outcomes, not promoted results.

### BD-0: stored exact backward traces

All $73$ stored height/target records over the nine cuts of
$(5,3),(7,4),(8,5)$ were exhaustive:

```math
56\text{ empty},\qquad17\text{ singleton},\qquad
\max|\operatorname{BackTrace}_h(x)|=1,
```

with no trace intersections. The analytic family above shows that this was a
low-height phenomenon, so no larger singleton census is requested.

### BD-1: arc-conditioned centered residuals

On $24000$ stored profiles, eight target labels, three radius panels, and

```math
(n,u)=(65,41),(149,94),(233,147),(317,200),(401,253),(485,306),
```

exact covariant arc-kernel subtraction left $11/18$ cells in which zero was a
unique extreme of at least one centered self/pair coordinate; $7/18$ were
absorbed. All $12$ reconstructed witnesses had a nonzero wrapped equation

```math
3^vx-2^\ell y=mD,qquad m\ne0.
```

No same-panel/coordinate/direction survivor repeated for three consecutive
rows, so no held-out or scaling gate opened. There is currently no proved
lossless map between these residuals and exact seam traces.

## Requested Final BHC Analysis

Starting from the exact affine-quiver facts above and the coefficient-ring,
positivity, and notation firewalls in Packet 13.4, decide whether the BHC
route can produce a meaningful necessary condition on a hypothetical full-$D$
zero.

A positive answer must do more than name a filtered category. Please:

1. define the objects, filtration-preserving morphisms, and admissible exact
   sequences (or a precise equivalent structure);
2. construct a canonical boundary/relative source from the positive cyclic
   carry and legal Pascal data, rather than subtracting an unwanted character;
3. define cyclic rerooting/arc transport on that source and its full return;
4. exhibit an invariant not determined by character, interval multiplicities,
   Hall-wedge membership, or the ordinary quotient; and
5. prove an explicit zero-facing implication: a vanishing, nonvanishing,
   rank, extension, positivity, incidence, or compatibility condition that
   restricts legal words or bridges.

Two possible entrances, not prescriptions, are: whether the one-step carry
recurrence canonically links the physical blocks into a second quiver or
filtration; and whether a Rees/filtered extension class retains the legal
Pascal presentation erased by interval splitting. Any construction must prove
canonicity and rerooting coherence.

If no such constraint is available, give the strongest local no-go theorem
you can: identify a natural class of filtered/relative constructions that
still factors through character, support, or the bounded ordinary quotient,
and state the precise additional datum any surviving BHC object would need.
It is acceptable—and useful—to conclude that the present BHC route should be
frozen.

Finally, give a compact strategic verdict on the concern above. In particular,
should the next epoch center instead on full-$D$ pointwise estimates,
multiseam state-complexity lower bounds, the critical support--height band,
and formal incompleteness of bounded summaries? Do not design a large new
program; identify only the most direct analytic bridge exposed by the BHC
verdict.

Stay primarily analytic and symbolic. Small bounded calculations are allowed
only to test a stated lemma. Do not propose a large census. Distinguish proved,
conditional, conjectural, and falsified claims, and do not return only a
metaphorical Hall, geometric, or Langlands analogy.
