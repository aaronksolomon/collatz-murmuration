# AB Minimax Theorem

This note gives a self-contained proof of the AB minimax theorem on the rows
used in the cycle-length argument. The exploratory history is preserved in
`ab-minimax-development-notes.md`.

## Statement

Fix a parity length $n$, one-count $u$, and zero-count

```math
v=n-u,
```

in the positive-denominator strip

```math
v\le u<2v,
\qquad
D=2^n-3^u>0.
```

For a cyclic parity word $b$ with these counts, let

```math
x(b)=(x_0(b),\ldots,x_{n-1}(b))
```

be the unique positive rational cyclic solution associated with $b$.

Define

```math
A=10,
\qquad
B=110.
```

The AB block counts forced by $(n,u)$ are

```math
a=2v-u,
\qquad
b=u-v.
```

If $b=0$, let $b_{\text{AB}}$ be the all-$A$ word. If $b>0$, let
$b_{\text{AB}}$ be the upper mechanical cyclic arrangement of these $a$ copies
of $A$ and $b$ copies of $B$.

**Theorem.** On every row satisfying $v\le u<2v$ and $D>0$,

```math
\min_i x_i(b_{\text{AB}})
  =
\max_b \min_i x_i(b),
```

where the maximum is over all cyclic parity words with length $n$ and
one-count $u$.

The proof has two parts:

1. every non-$A/B$ word admits a strict ascent move that raises its minimum
   coordinate;
2. inside the $A/B$ class, the upper mechanical necklace gives the largest
   minimum.

## Preliminaries

The accelerated Collatz step is

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

Because $D>0$, the cyclic solution is positive. In any positive cyclic profile,
every minimum occurs at a $01$ boundary and every maximum at a $10$ boundary:

- if $x_i$ is minimal, the outgoing bit cannot be $0$, since then
  $x_{i+1}=x_i/2<x_i$;
- the incoming bit cannot be $1$, since then
  $x_{i-1}=(2x_i-1)/3<x_i$.

Thus it is enough to compare the closed cycle at successive $01$ boundaries.

Write a general cyclic word in boundary-run form

```math
(r_i,s_i)=1^{r_i}0^{s_i},
\qquad
r_i,s_i\ge1,
```

from one $01$ boundary to the next, and use the shifted coordinate

```math
y=x+1.
```

One run block acts by

```math
F_{r,s}(y)
  =
\frac{3^r}{2^{r+s}}y+1-2^{-s}.
```

At fixed $(n,u)$, the full-cycle multiplier is $3^u/2^n<1$. Therefore, if one
local arc is replaced by another with the same multiplier and larger additive
term, then the entrance fixed point of the closed cycle strictly increases.
Every unchanged complementary arc then increases pointwise because all maps are
increasing.

## Lemma 1: Zero Defects Ascend

**Lemma.** If a word in the theorem strip contains a zero-run of length at least
$2$, then there is a count-preserving local move that strictly raises the global
minimum.

**Proof.** There are two cases.

### Case 1: a mixed long block

If some block has $r,s\ge2$, replace

```math
(r,s)
\longrightarrow
(r-1,1),(1,s-1).
```

The old and new local arcs have the same multiplier, while direct composition
gives

```math
F_{1,s-1}\!\circ F_{r-1,1}(y)-F_{r,s}(y)
  =
2^{-(s+1)}
  >
0.
```

Hence every old boundary outside the modified arc rises strictly. The only new
boundary is $F_{r-1,1}(y_{\text{in}})$, and a direct comparison shows

```math
F_{r-1,1}(y_{\text{in}})
  \ge
\min\!\left(
y_{\text{in}},
F_{r,s}(y_{\text{in}})
\right).
```

So the modified arc never dips below the old local floor.

### Case 2: a transported zero defect

Otherwise every long zero-run has the form

```math
C_s=(1,s),
\qquad
s\ge2.
```

Since $u\ge v$, not every one-run can have length $1$. Choose a long zero-run
and walk backward to the nearest earlier block with one-run length at least
$2$. The intervening blocks are all

```math
A=(1,1),
```

so the local pattern is

```math
L_r A^k C_s
\longrightarrow
L_{r-1} A^{k+1} C_{s-1},
\qquad
L_r=(r,1).
```

The multiplier is again unchanged. Using

```math
A^k(y)
  =
2+\left(\frac34\right)^k(y-2),
```

direct composition gives

```math
F_{1,s-1}\!\circ A^{k+1}\!\circ F_{r-1,1}(y)
-
F_{1,s}\!\circ A^k\!\circ F_{r,1}(y)
  =
\frac{2^{-s}}{8}\left(16-9\left(\frac34\right)^k\right)
  >
0.
```

The inserted $A$-iterates move monotonically toward the fixed point $2$. If the
entrance is at most $2$, then the first new boundary is already at least the old
entrance and all later inserted boundaries stay above it. If the entrance is at
least $2$, then all inserted $A$-boundaries stay at least $2$, and direct
comparison of the final inserted $A$-boundary with the old exit shows that it is
no smaller than the old exit. Thus every new intermediate boundary is at least
the smaller of the old entrance and old exit values. Since the old global floor
is no larger than either old endpoint, the modified arc stays above the old
global floor.

Thus, in both cases, every unchanged old boundary rises strictly and every new
boundary stays at least at the old global floor. Equality at a newly inserted
boundary can only occur at $y=2$, which would put the whole orbit on the
alternating $\{1,2\}$ cycle and is incompatible with the defect under
consideration. Hence the global floor rises strictly.

Repeating the move removes every zero-run of length at least $2$. $\square$

## Lemma 2: Long One-Runs Ascend After Zero Cleanup

After Lemma 1, every zero-run has length $1$. Write the remaining run maps as

```math
G_r(y)=F_{r,1}(y)
  =
\frac{3^r}{2^{r+1}}y+\frac12.
```

**Lemma.** If some one-run has length at least $3$, then there is a
count-preserving local move that strictly raises the global minimum.

**Proof.** Since $u<2v$ in the theorem strip, the average one-run length is
less than $2$. Hence if one run has length at least $3$, some run has length
$1$.

Choose a run $r\ge3$ and the next cyclic run of length $1$ after it. Every
intervening run has length at least $2$. Transfer one odd step forward:

```math
(r,q_1,\ldots,q_k,1)
\longrightarrow
(r-1,q_1,\ldots,q_k,2),
\qquad
q_j\ge2.
```

The multiplier is unchanged. Direct composition gives

```math
G_2\circ G_{q_k}\circ\cdots\circ G_{q_1}\circ G_{r-1}(y)
-
G_1\circ G_{q_k}\circ\cdots\circ G_{q_1}\circ G_r(y)
  =
\frac{3}{16}
\left[
1+
\sum_{j=1}^{k}
\prod_{t=j}^{k}\frac{3^{q_t}}{2^{q_t+1}}
\right]
  >
0.
```

Hence the new local arc has the same multiplier and a strictly larger additive
term.

The new arc has run lengths at least $2$ throughout. On positive solutions,

```math
G_r(y)-y
  =
\left(\frac{3^r}{2^{r+1}}-1\right)y+\frac12
  >
0
\qquad
(r\ge2),
```

because each positive cycle boundary satisfies $y>1$. Thus every boundary
inside the modified arc lies above its entrance. The entrance rises strictly,
and the complementary arc rises pointwise from that larger entrance. Hence the
global minimum rises strictly. $\square$

## Corollary 3: Reduction to $A/B$ Words

Repeatedly apply Lemma 1 until all zero-runs are isolated, then repeatedly apply
Lemma 2 until every one-run has length $1$ or $2$. A minimax word cannot admit
either strict ascent. Therefore every minimax word in the theorem strip is a
cyclic composition of

```math
A=(1,1)=10,
\qquad
B=(2,1)=110.
```

The counts of these blocks are forced by

```math
a+b=v,
\qquad
a+2b=u,
```

so

```math
a=2v-u,
\qquad
b=u-v.
```

## Inner $A/B$ Minimax Theorem

If $b=0$, Corollary 3 leaves only the all-$A$ necklace, so the theorem is already
proved. Assume now that $b\ge1$. It remains to compare only the cyclic order of
the $A$ and $B$ blocks.

Let

```math
A(x)=\frac{3x+1}{4},
\qquad
B(x)=\frac{9x+5}{8},
```

and encode an $A/B$ necklace by the cyclic gap vector

```math
\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{b-1}),
\qquad
\gamma_j\in\mathbb Z_{\ge0},
\qquad
\sum_{j=0}^{b-1}\gamma_j=a,
```

where $\gamma_j$ is the number of $A$ blocks after the $j$th $B$ block.

Define the upper mechanical gap vector

```math
\gamma_j^\uparrow
  =
\left\lceil\frac{(b-j)a}{b}\right\rceil
  -
\left\lceil\frac{(b-j-1)a}{b}\right\rceil,
\qquad
0\le j<b.
```

### Boundary formula

Use the shifted coordinate

```math
\zeta=x-\frac13.
```

Then

```math
A(\zeta)=\frac34\zeta+\frac16,
\qquad
B(\zeta)=\frac98\zeta+\frac23,
```

so the $j$th composite gap block $BA^{\gamma_j}$ acts by

```math
G_{\gamma_j}(\zeta)
  =
\left(\frac98\right)\left(\frac34\right)^{\gamma_j}\zeta+\frac23.
```

For a rooted gap vector $\boldsymbol\gamma$, let

```math
A_{i,\ell}
  =
\sum_{r=1}^{\ell}\gamma_{i-r}
```

be the sum of the $\ell$ gaps immediately preceding boundary $i$. With

```math
R
  =
\left(\frac34\right)^a\left(\frac98\right)^b
  =
\frac{3^u}{2^n}
  <
1,
\qquad
\beta=\frac{2/3}{1-R},
```

the rooted boundary value is

```math
\zeta_i(\boldsymbol\gamma)
  =
\beta\left[
1+
\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{A_{i,\ell}}
\right].
```

At fixed $(a,b)$, ordering matters only through the predecessor arc sums
$A_{i,\ell}$.

### Lemma 4: ceiling root

For every cyclic gap vector $\boldsymbol\gamma$, there is a boundary $i_*$ such that

```math
A_{i_*,\ell}
  \ge
\left\lceil\frac{\ell a}{b}\right\rceil,
\qquad
1\le\ell<b.
```

**Proof.** Define centered partial sums

```math
S_0=0,
\qquad
S_j=\sum_{r=0}^{j-1}\left(\gamma_r-\frac{a}{b}\right)
\quad(1\le j\le b).
```

Since $S_b=S_0$, choose $i_*$ at a global maximum of the cyclic list
$S_0,\ldots,S_{b-1}$ and extend $S$ periodically with period $b$. Then

```math
A_{i_*,\ell}-\frac{\ell a}{b}
  =
S_{i_*}-S_{i_*-\ell}
  \ge0.
```

Integrality gives the ceiling bound. $\square$

### Lemma 5: mechanical equality case

For $\boldsymbol\gamma^\uparrow$, root $0$ satisfies

```math
A_{0,\ell}
  =
\left\lceil\frac{\ell a}{b}\right\rceil.
```

Every length-$\ell$ arc sum in $\boldsymbol\gamma^\uparrow$ is either

```math
\left\lfloor\frac{\ell a}{b}\right\rfloor
\quad\text{or}\quad
\left\lceil\frac{\ell a}{b}\right\rceil.
```

**Proof.** The first statement telescopes from the definition of
$\boldsymbol\gamma^\uparrow$. Any length-$\ell$ arc sum is a difference of two ceiling values
of the form

```math
\left\lceil x+\frac{\ell a}{b}\right\rceil-\lceil x\rceil,
```

which is one of the displayed integers. $\square$

### Proposition 6: sharp inner minimax

Among all $A/B$ necklaces with fixed block counts $(a,b)$,

```math
\max_{\boldsymbol\gamma} \min_i x_i(\boldsymbol\gamma)
  =
\min_i x_i(\boldsymbol\gamma^\uparrow).
```

**Proof.** By Lemma 4, every $\boldsymbol\gamma$ has some boundary $i_*$ whose predecessor
profile dominates the ceiling profile. Since $0<3/4<1$ and $\beta>0$,

```math
\min_i \zeta_i(\boldsymbol\gamma)
  \le
\zeta_{i_*}(\boldsymbol\gamma)
  \le
\beta\left[
1+
\sum_{\ell=1}^{b-1}
\left(\frac98\right)^\ell
\left(\frac34\right)^{\lceil \ell a/b\rceil}
\right].
```

By Lemma 5, root $0$ of $\gamma^\uparrow$ has those ceiling arc sums exactly. Every
other root has no larger predecessor sum at any length, so root $0$ is a trough
and attains the displayed envelope. Therefore

```math
\min_i \zeta_i(\boldsymbol\gamma)
  \le
\min_i \zeta_i(\gamma^\uparrow)
```

for every $\boldsymbol\gamma$. Adding back $x=\zeta+1/3$ proves the claim. $\square$

## Proof of the Theorem

By Corollary 3, any row maximizer must be an $A/B$ necklace with the forced
block counts $(a,b)=(2v-u,u-v)$. If $b=0$, there is only the all-$A$ necklace.
If $b\ge1$, Proposition 6 shows that among those necklaces the upper mechanical
arrangement $b_{\text{AB}}$ has the largest minimum. Therefore

```math
\min_i x_i(b_{\text{AB}})
  =
\max_b \min_i x_i(b).
```

$\square$

## Remark on the Cycle-Length Application

The block product identity

```math
R
  =
\left(\frac34\right)^a\left(\frac98\right)^b
  =
\frac{3^u}{2^n}
```

connects the $A/B$ proof directly to the denominator

```math
D=2^n-3^u.
```

The minimax theorem supplies the sharp row maximizer. The remaining work in the
cycle-length program is downstream: estimate that AB minimum well enough over
the top feasible rows to obtain useful global length bounds.
