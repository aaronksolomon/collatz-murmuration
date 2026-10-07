# OTTER12 — selected-event renewal and finite-window closure mass

## Status, ownership, and main result

This is the analytic proof receipt for the explicitly resumed, still
unreturned OTTER12/01 task. The contract/token gate was read by root at
`main@4c23b23588bdcd9c3affcfdcb9c9e55e8b5fb165`. No identity was claimed by
this helper, and no remote write, research scan, or numerical execution was
performed.

Inputs are [IBEX12/06 I13–I14](../../2026-10-06-cr12-IBEX12-06-work.md),
source blob `290f04a33b94879a7326991dac46124d7320fee5`, with clean
independently audited formulas in the
[owned IBEX audit](ibex-selected-corridor-independent-audit.md), especially IC-A3 and
the near-minimum CT2/IC7 transfer. The numerical-minimum shell height is
kept distinct from canonical height throughout.

Root supplied the exact potential in SRM2 below; `identity_check`
independently checked it. The delay map, state envelope, and renewal-mass
synthesis were developed in this helper's assigned task and independently
checked by `independent_structure`, including the cyclic basin accounting
and exact constants. These are scoped analytic partial results, not a
cycle-exclusion theorem or canonical promotion.

**Main consequence.** For one actual positive odd-state cycle with minimum
$m\ge33$, define


```math

R=\frac1{2^{n/u}-3},\qquad
\mathcal W=\sum_t\log\left(1+\frac1{3X_t}\right),
\qquad S_3=\{t:d_t^{(3)}=1,\ e_t=1\}.

```


Then the selected sources in the single common window


```math

\boxed{m\le X_t\le2R+\tfrac12}

```


carry


```math

\boxed{
\sum_{\substack{t\in S_3\\X_t\le2R+1/2}}
\log\left(1+\frac1{3X_t}\right)
>\frac{\mathcal W}{54}.
}
\tag{SRM0}

```


The wider window $X_t\le3R+1/2$ carries more than
$\mathcal W/27$. More generally SRM7 supplies a continuous
window/mass tradeoff. A separate bounded-delay map gives a cardinality
transfer from any actual low-state or low-shell population. These results
upgrade CT2's one-event existence to quantitative selected mass in a
finite window, while preserving the actual cycle and selected genealogy.

## SRM1. Common witness and exact quantities

Retain one actual positive odd integer cycle of least period $u$, with


```math

2^{e_t}X_{t+1}=3X_t+1,\quad e_t\ge1,
\quad g_t=e_t-1,\quad n=\sum_te_t,\quad z=n-u,
\quad m=\min_tX_t\ge33.

```


Let


```math

J_t=\lfloor3\log_2X_t\rfloor,
\qquad y_t=\{3\log_2X_t\}\in[0,1),
\qquad H_t=J_t-\lfloor3\log_2m\rfloor\ge0.

```


IBEX I13–I14 supplies a binary third-shell word $d_t=d_t^{(3)}$ with


```math

H_{t+1}-H_t=1+d_t-3g_t.
\tag{SRM1a}

```


Its cyclic word is tiled by $1110$ and $11110$. In particular,
zeros are separated by at least three ones, and any consecutive block of
$k$ positions contains at most $\lceil k/4\rceil$ zeros.

Define selected sources by


```math

S_3=\{t:d_t=1,\ g_t=0\}.

```


They are exactly the $+2$ shell-height steps. On an unselected step,
$d_t=1$ forces $g_t\ge1$, so its height increment is at most
$-1$; when $d_t=0$, the increment is at most $+1$.

Write the harmonic and logarithmic closure weights as


```math

h(x)=1/x,\qquad w(x)=\log(1+1/(3x)),

```



```math

\mathcal H(A)=\sum_{t\in A}h(X_t),\qquad
\mathcal W(A)=\sum_{t\in A}w(X_t),

```


with $\mathcal H,\mathcal W$ denoting sums over the entire phase
set. Here $\log$ is natural; changing its base scales every
$\mathcal W$ equally.

Ordinary closure gives


```math

2^n=\prod_t(3+1/X_t),\qquad
\mathcal W=\log(2^n/3^u)=u\,w(R),
\quad R=\frac1{2^{n/u}-3}>0.
\tag{SRM1b}

```


Since every $X_t\ge m$, this product implies $R\ge m$.
Arithmetic mean at least geometric mean gives another useful exact
inequality:


```math

3+\frac{\mathcal H}{u}
\ge\left(\prod_t(3+1/X_t)\right)^{1/u}
=3+\frac1R,
\qquad \boxed{\mathcal H\ge u/R.}
\tag{SRM1c}

```


## SRM2. Root's exact potential forces global selected mass

Set


```math

V_t=\frac{2^{y_t}}{X_t}
=\frac{X_t^2}{2^{J_t}},\qquad
a_t=\frac{3X_t+1}{2X_t}>\frac32.

```


The symbol $a_t$ here is an actual state ratio, not a canonical
mechanical carry. From $X_{t+1}/X_t=a_t/2^{g_t}$ and SRM1a,


```math

\boxed{
\frac{V_{t+1}}{V_t}
=a_t^2\,2^{g_t-1-d_t}.
}
\tag{SRM2a}

```


On $S_3$, $g_t=0,d_t=1$, hence
$V_{t+1}/V_t>9/16$. Off $S_3$, one has $g_t\ge d_t$,
and therefore $V_{t+1}/V_t>9/8$. Telescoping the potential around
the same cycle yields


```math

0=\sum_t(V_{t+1}-V_t)
>\frac18\sum_{t\notin S_3}V_t
-\frac7{16}\sum_{t\in S_3}V_t.

```


Consequently


```math

\sum_{t\in S_3}V_t>\frac29\sum_tV_t.

```


Since $1/X_t\le V_t<2/X_t$,


```math

\boxed{\mathcal H(S_3)>\mathcal H/9.}
\tag{SRM2b}

```


The elementary inequalities


```math

\frac1{3x+1}<w(x)<\frac1{3x},\qquad
\frac1{3x+1}\ge\frac{m}{3m+1}\frac1x
\quad(x\ge m)
\tag{SRM2c}

```


therefore give


```math

\mathcal W(S_3)
>\frac{m}{3(3m+1)}\mathcal W
\ge\frac{11}{100}\mathcal W.
\tag{SRM2d}

```


This global potential estimate is stronger than the global mass bound
obtained from the coarse renewal kernel below. It also proves that
$S_3$ is nonempty. It does not alone identify the state window carrying
that selected mass; the following transport preserves that additional
information.

## SRM3. Bounded-delay map from an actual low-shell population

For each phase $t$, let


```math

\tau(t)=\min\{k\ge0:t+k\in S_3\},\qquad
f(t)=t+\tau(t)\pmod u.

```


Because $S_3\ne\varnothing$, $0\le\tau(t)<u$, and all
transitions before $f(t)$ are unselected. A selected source maps to
itself with delay zero.

On an unselected prefix of length $k$, zero separation and SRM1a give


```math

H_{t+k}-H_t
\le-k+2\lceil k/4\rceil.
\tag{SRM3a}

```


For $h=2q$, an entirely unselected prefix of length $4q+3$
starting at height at most $h$ would end at height at most $-1$.
For $h=2q+1$, the same contradiction occurs at length $4q+4$.
Thus, defining


```math

D(h)=2h+2-(h\bmod2),

```


we have


```math

\boxed{H_t\le h\quad\Longrightarrow\quad\tau(t)\le D(h).}
\tag{SRM3b}

```


The largest possible right side of SRM3a over all prefix lengths is one.
Therefore, before or at the selected source,


```math

\boxed{H_{f(t)}\le H_t+1.}
\tag{SRM3c}

```


For any actual phase population $P\subseteq\{t:H_t\le h\}$, the
map $f$ lands in $S_3\cap\{H\le h+1\}$. Each image has at
most $D(h)+1$ preimages in $P$: for each possible delay there is
at most one predecessor phase in the cycle. Hence


```math

\boxed{
\#\bigl(S_3\cap\{H\le h+1\}\bigr)
\ge\left\lceil\frac{|P|}{D(h)+1}\right\rceil.
}
\tag{SRM3d}

```


The coarser denominator $2h+3$ is always safe. Cyclic wrap-around
does not increase multiplicity; the first-hit delays are less than $u$.

## SRM4. The first selected source stays in a small actual state window

Let


```math

F(x)=\frac{3x+1}{2},\qquad Q(x)=\frac{3x+1}{4}.

```


On an unselected $d=0$ step, $X_{t+1}\le F(X_t)$. On an
unselected $d=1$ step, $X_{t+1}\le Q(X_t)$. Both maps are
increasing, and $Q(x)<x$ for $x>1$.

Between two successive zero phases there are at least three one phases.
As long as the segment is unselected, its map from the first zero-source
state to the next zero-source state is bounded by


```math

Q^3(F(x))=\frac{81x+101}{128}\le x
\quad\text{whenever }x\ge101/47.
\tag{SRM4a}

```


The actual floor $m\ge33$ more than suffices. Any initial one-phase
steps decrease the state before the first zero. Zero-source states then
do not increase from block to block; the one-step peak after a zero is
at most $F(X_t)$. A final incomplete block cannot exceed that peak.
Thus


```math

\boxed{X_{f(t)}\le F(X_t)=\frac{3X_t+1}{2}.}
\tag{SRM4b}

```


For any $W\ge m$, set


```math

h_W=\lfloor3\log_2W\rfloor-\lfloor3\log_2m\rfloor.

```


The same map sends $P_W=\{t:X_t\le W\}$ into selected sources in
$[m,(3W+1)/2]$, with preimage multiplicity at most
$D(h_W)+1$. In particular,


```math

\boxed{
\#\{t\in S_3:X_t\le(3W+1)/2\}
\ge\left\lceil\frac{\#P_W}{D(h_W)+1}\right\rceil.
}
\tag{SRM4c}

```


One may use $h_W\le\lceil3\log_2(W/m)\rceil$ for a simpler
bound. This is a quantitative selected-source map on a single actual
cycle. It is not an identification of $H$ with canonical height
$L_t$.

## SRM5. A uniform harmonic-mass bound for each first-hit basin

Put


```math

p=\frac{3+1/m}{4}\le\frac{25}{33}.

```


Consider $k$ unselected transitions from phase $t$ to its first
selected source $s=f(t)$. If $Z_k$ is the number of zero bits on
the segment, then $Z_k\le\lceil k/4\rceil$. Every one bit has
exponent at least two, and every zero bit exponent at least one. Hence


```math

\sum_{j=0}^{k-1}e_{t+j}\ge2k-Z_k.

```


Ordinary state ratios, with every state at least $m$, give


```math

\frac{X_s}{X_t}
=\prod_{j=0}^{k-1}\frac{3+1/X_{t+j}}{2^{e_{t+j}}}
\le p^k2^{Z_k}
\le p^k2^{\lceil k/4\rceil}.

```


Thus the correctly oriented reciprocal bound is


```math

\boxed{
\frac1{X_t}
\le\frac{p^k2^{\lceil k/4\rceil}}{X_s}.
}
\tag{SRM5a}

```


The basins $f^{-1}(s)$, $s\in S_3$, partition all phases. Each
contains at most one phase of any given delay $k$, and includes its
selected source at $k=0$. Summing the nonnegative kernel over all
possible delays bounds any finite basin. Splitting by $k\bmod4$
gives


```math

C(p):=\sum_{k\ge0}p^k2^{\lceil k/4\rceil}
=\frac{1+2p+2p^2+2p^3}{1-2p^4}.
\tag{SRM5b}

```


The denominator is positive for $p\le25/33$. The function is
increasing there, either termwise or directly from its positive series.
At the worst retained floor,


```math

\boxed{
C(p)\le C(25/33)=\frac{5375271}{404671}<14.
}
\tag{SRM5c}

```


The exact fraction follows from
$33^4-2\cdot25^4=404671$ and
$1+2p+2p^2+2p^3=162887/35937$ at $p=25/33$.
These are analytic rational identities, not numerical execution.

For every phase subset $P$, summing only its contributions to each
basin gives


```math

\boxed{\mathcal H(P)<C(p)\,\mathcal H(f(P)).}
\tag{SRM5d}

```


The strict inequality is available for nonempty $P$ because the
actual basins are finite while the bounding positive geometric series
is infinite. A weak inequality would already suffice for the later
strict conclusions.

## SRM6. Localizing a fixed fraction of harmonic mass

Let $\alpha>1$ and take the actual low-state population


```math

P_\alpha=\{t:X_t\le\alpha R\}.

```


Using only the total number $u$ of phases, its complement has


```math

\mathcal H(P_\alpha^c)
<\frac{u}{\alpha R}
\le\frac{\mathcal H}{\alpha},

```


where SRM1c supplies the final inequality. Therefore


```math

\mathcal H(P_\alpha)>
\left(1-\frac1\alpha\right)\mathcal H.
\tag{SRM6a}

```


SRM4b sends every member of $P_\alpha$ into the single selected-source
window


```math

A_\alpha=
\left\{t\in S_3:
X_t\le\frac{3\alpha R+1}{2}\right\}.

```


Its image is a subset of $A_\alpha$. Applying SRM5d and then SRM6a
gives


```math

\boxed{
\mathcal H(A_\alpha)
>\frac{1-1/\alpha}{C(p)}\,\mathcal H.
}
\tag{SRM6b}

```


No separately selected endpoint, root, or population is substituted in this
argument: the actual low states are mapped to their own next selected
sources on the same cycle.

## SRM7. Finite-window logarithmic closure mass

By SRM2c, $\mathcal W(A)>[m/(3m+1)]\mathcal H(A)$ for every
nonempty phase set, while $\mathcal H>3\mathcal W$. Hence SRM6b
implies


```math

\boxed{
\mathcal W(A_\alpha)
>\frac{3m}{3m+1}\,
\frac{1-1/\alpha}{C(p)}\,\mathcal W.
}
\tag{SRM7a}

```


For $m\ge33$, the reciprocal of the prefactor apart from
$1-1/\alpha$ is bounded by


```math

C_{\log}:=\frac{100}{99}\frac{5375271}{404671}
<\frac{27}{2}.
\tag{SRM7b}

```


The final comparison is the exact integer inequality


```math

200\cdot5375271=1075054200
<1081685583=27\cdot99\cdot404671.

```


Thus the uniform family of bounds is


```math

\boxed{
\mathcal W\!\left(
S_3\cap\left\{X\le\frac{3\alpha R+1}{2}\right\}\right)
>\frac{2}{27}\left(1-\frac1\alpha\right)\mathcal W,
\qquad \alpha>1.
}
\tag{SRM7c}

```


Two convenient specializations are


```math

\boxed{
\mathcal W(S_3\cap\{X\le3R+1/2\})>\mathcal W/27
}\quad(\alpha=2),
\tag{SRM7d}

```



```math

\boxed{
\mathcal W(S_3\cap\{X\le2R+1/2\})>\mathcal W/54
}\quad(\alpha=4/3).
\tag{SRM7e}

```


Because these are exponent-one sources, their actual successors are
$(3X+1)/2$. For the tighter window in SRM7e, both source and successor
therefore lie in the common larger window
$[m,3R+5/4]$. The selected-source mark is retained on these actual
edges; no independent incoming selection is substituted.

## SRM8. Audit of the simpler direct-tail route and its count correction

Root's potential alone, combined with an unrestricted cardinality tail,
also gives a valid weaker localization:


```math

\mathcal W(S_3\cap\{X>12R\})<\frac{u}{36R},
\quad
\mathcal W=uw(R)>\frac{u}{3R+1}.

```


Since $R\ge33$, the high share is less than $25/297$, so


```math

\mathcal W(S_3\cap\{X\le12R\})
>\left(\frac{11}{100}-\frac{25}{297}\right)\mathcal W
=\frac{767}{29700}\mathcal W>\mathcal W/40.

```


The initially considered estimate $N_{e=1}\le u-z$ is false for a
general alphabet: $\sum g_t=z$ implies
$N_{e>1}\le z$, hence $N_{e=1}\ge u-z$. It must not be used
to halve this tail bound.

An actually licensed upper count is
$|S_3|\le|D_3|=3z-u<4u/5$, on the IBEX $m\ge33$ domain.
It improves the direct-tail window to $10R$, with selected mass more
than $(289/9900)\mathcal W>\mathcal W/40$. SRM7's transport proof
gives the stronger localization above without needing either selected
cardinality estimate.

## SRM9. What has been forced, and the remaining capacity predicate

The new quantitative statements are separate in their information:

1. SRM3–SRM4 map every supplied low-shell or low-state population to actual
   selected sources, with a bounded delay, an explicit enlarged window,
   and bounded preimage multiplicity.
2. SRM2 forces a universal global harmonic/logarithmic mass share on
   $S_3$.
3. SRM5–SRM7 use actual unselected contraction to put a definite share of
   the total logarithmic closure mass into one bounded selected-source
   window, even without a prior large cardinality population there.

A fixed logarithmic mass share is not automatically a fixed fraction of
the $u$ phases. For example, SRM7e implies the exact cardinality lower
bound


```math

\#(S_3\cap\{X\le2R+1/2\})
>\frac{u\,w(R)}{54\,w(m)},

```


but $m/R$ has not been bounded below here. Nor does a one-source mass
bound by itself force a pair with a prescribed incoming genealogy or
valuation depth.

All the renewal, potential, and mass arguments also make sense for a
positive rational cycle with integer exponents and the same floor. They
therefore do not independently exclude the noninteger closed controls.
Integer distinctness and integer spacing in the now common window are
the additional capacity conditions to apply. Selected integer sources
have $X\equiv3\pmod4$, so a concrete necessary weighted packing
comparison is available against the finite progression of such integers
in $[m,2R+1/2]$. This receipt does not claim that its capacity is
already too small.

The next precise predicate is consequently a selected, same-window
integer capacity or same-window selected-pair restriction strong enough
to contradict the forced mass or its bounded-delay population. The
earlier claim that no quantitative selected mass can be placed in any
common finite window is no longer the correct stopping boundary.
