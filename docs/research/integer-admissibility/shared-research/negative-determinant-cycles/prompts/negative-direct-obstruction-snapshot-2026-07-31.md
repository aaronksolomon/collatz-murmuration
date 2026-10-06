# Signed Direct-Obstruction Snapshot

Date: 2026-07-31

Status: **prepared; not submitted**

Purpose: compact self-contained handoff of the cap-free negative-cycle
contrast results, with the common positive-cycle interface made explicit.

Assumed prior context: the recipient knows the Collatz problem, the shared
working symbols $(n,u,z,D)$, and the recent CTF framework. Every new symbol
and every result needed from the negative-cycle round is stated below; no
repository access or unrecorded local shorthand is required.

## Setting

Let a primitive signed odd cycle have $u$ odd phases. In magnitude
orientation write $x_t>0$ and

```math
2^{\gamma_t+1}x_{t+1}-3x_t=\sigma,
\qquad
\sigma:=\operatorname{sgn}(D),
```

where

```math
n:=\sum_{t=0}^{u-1}(\gamma_t+1),
\qquad
z:=n-u=\sum_t\gamma_t,
\qquad
D:=2^n-3^u,
\qquad
Q:=|D|.
```

Put

```math
\delta:=\#\{t:\gamma_t>0\}.
```

The discussion excludes the already classified cycles $+1,-1,-5,-17$
when referring to a **new** cycle.

## Exact Descent-Compressed Criterion

For $\delta\ge1$, list the positive-gap sites cyclically as $\tau_j$ and
set

```math
h_j:=\gamma_{\tau_j}>0,
\qquad
d_j:=\tau_{j+1}-\tau_j\pmod u
```

using the least positive cyclic distance. Thus
$\sum_jh_j=z$ and $\sum_jd_j=u$. Define

```math
\mathscr H_j
:=
\sum_{\ell=0}^{\delta-1}
2^{\sum_{r=0}^{\ell-1}(h_{j+r}+d_{j+r})}
(2^{h_{j+\ell}}-1)
3^{\sum_{r=\ell}^{\delta-2}d_{j+r}}.
```

Then, for a primitive gap necklace,

```math
\boxed{
Q\mid\mathscr H_j\text{ for one }j
\iff
Q\mid\mathscr H_j\text{ for every }j
\iff
\text{signed integer closure}.}
```

Hence

```math
\boxed{
\min_j\mathscr H_j<Q
\Longrightarrow
\text{no signed integer cycle}.}
```

The local sources are not independent congruences. They satisfy

```math
\boxed{
2^{h_j+d_j}\mathscr H_{j+1}
-3^{d_{j-1}}\mathscr H_j
=D(2^{h_j}-1).}
```

On the divisible branch, the positive odd quotients
$M_j:=\mathscr H_j/Q$ obey

```math
\boxed{
2^{h_j+d_j}M_{j+1}
-3^{d_{j-1}}M_j
=\sigma(2^{h_j}-1).}
```

They localize the global magnitude minimum:

```math
\boxed{
m+\sigma=2^{d_*}q_*,
\qquad
d_*\ge2,
\qquad
q_*\in2\mathbb Z+1,
\quad q_*>0.}
```

## Negative Consequences

At a global minimum,

```math
\gamma_t=0,
\qquad
m\equiv1\pmod4
\quad(D<0).
```

The cases $m=1,5$ force $-1,-5$. Therefore every new negative cycle has

```math
m\ge9,
\qquad
\frac nu>\log_2\frac{26}{9}>\frac32,
\qquad
\frac zu>\frac12.
```

The exact low-descent classification is

| $\delta$ | negative least-period cycle |
|---:|---|
| $0$ | $-1$ |
| $1$ | $-5$ |
| $2$ | $-17$ |

Thus every new negative cycle has $\delta\ge3$. Here $\delta$ counts
positive-gap sites; Simons's $m$-cycle count is the number of cyclic runs
in that support and is at most $\delta$.

There is extra rigidity on the tight negative size boundary. If
$\min_j\mathscr H_j=Q$ at $j$, put

```math
p:=d_{j-1},
\qquad
q:=d_j,
\qquad
h:=h_j.
```

Then

```math
\nu_2\!\left(3^p-(2^h-1)\right)=h+q,
```

so exactly:

```math
h\ge3\text{ is impossible};
```

```math
h=2\Longrightarrow p>1,\ \nu_2(p-1)=q;
```

```math
h=1\Longrightarrow q\ge2,\ \nu_2(p)=q-1.
```

The $-5$ and $-17$ cycles both realize the $h=1$ alternative.

## Why Standard Runs Do Not Yet Add A Second Obstruction

Across a gap pair $(0,1)$,

```math
8x_{\mathrm{out}}-9x_{\mathrm{in}}=5\sigma.
```

With $S:=x+5\sigma$, a run $(0,1)^k$ has

```math
S_{\mathrm{in}}=8^kh,
\qquad
S_{\mathrm{out}}=9^kh.
```

The complementary-block pin is algebraically equivalent to ordinary
full-lap divisibility. Likewise, the descent-source congruences propagate
through the displayed neighboring-source identity. Neither currently
supplies an independent second modulus.

## Exact Finite Check

An exhaustive arbitrary-precision census covered every primitive binary
necklace of length $1\le n\le20$ with at least one odd bit and $D<0$.

| quantity | exact count |
|---|---:|
| primitive negative necklaces | $16{,}100$ |
| $\min_j\mathscr H_j<Q$ | $13{,}769$ |
| size survivors | $2{,}331$ |
| exact divisibility hits | $3$ |

The three hits were exactly $-1,-5,-17$. For $\delta\ge3$ there were no
divisibility hits through length $20$. This is an exact finite statement
only; it implies nothing for $n>20$.

## Common Positive/Negative Residual Problem

Outside the classified low-descent cycles, both signs reduce to primitive
gap necklaces satisfying

```math
0<z<u,
\qquad
\delta\ge3,
\qquad
\sigma D>0,
\qquad
Q\le\min_j\mathscr H_j,
\qquad
Q\mid\mathscr H_j.
```

This is a complete cap-free candidate language, not a nonexistence proof.
The remaining direct target is a **high-descent source-nonattainment
theorem**: force some $\mathscr H_j<Q$, force
$Q\nmid\mathscr H_j$, or exclude positive odd periodic solutions of the
$M_j$ recurrence for $\delta\ge3$.

Brox's known analytic saving degenerates exponentially with $\delta$.
The tight-boundary two-adic refinement above is negative-only. Cap towers
may still be useful as a complexity-control mechanism, but they are not
needed to state the exact residual cycle set.

## Sources And Attribution

The imported ingredients used above are:

1. **Descent sources and few-descents bounds.** Thomas Brox,
   [“Collatz cycles with few descents,”](https://doi.org/10.4064/aa-92-2-181-188)
   *Acta Arithmetica* **92** (2000), 181–188. Lemma 3.1 supplies the exact
   descent-source divisibility criterion; Theorem 1.1 and Corollary 1.2
   supply the few-descents finiteness result and quantitative estimate;
   Remark 2.3 supplies the non-descending boundary.
2. **Positive one-cycle classification.** R. P. Steiner, “A theorem on the
   Syracuse problem,” in *Proceedings of the Seventh Manitoba Conference on
   Numerical Mathematics and Computing* (University of Manitoba, 1977),
   *Congressus Numerantium* **20**, Utilitas Mathematica, 1978, 553–559.
3. **Positive and negative two-cycle classifications.** John L. Simons,
   [“A simple (inductive) proof for the non-existence of 2-cycles of the
   $3x+1$ problem,”](https://doi.org/10.1016/j.jnt.2006.05.011)
   *Journal of Number Theory* **123** (2007), 10–17. The main theorem gives
   the positive result; Section 6 treats the $3x-1$ analogue and isolates
   the cycle represented here by $-17$.

The signed source recurrence, quotient/minimum localization, tight negative
two-adic boundary, standard-run equivalence, and length-$20$ census are
derivations or computations of the present round, not claims attributed to
those papers.
