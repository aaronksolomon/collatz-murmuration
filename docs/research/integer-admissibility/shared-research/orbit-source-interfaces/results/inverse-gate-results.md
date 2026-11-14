# Forced comparison gates for matched-depth inverse minima

Date: 2026-11-13. Status: attributed analytic intake;
[review record](../work/intake-work.md).
This file follows the [results standard](../../../../results-file-standard.md).
Source: Claude (Anthropic), ChatGPT (OpenAI), Gemini (Google), submitted
by u/baton_relay, *Inverse minima for balanced Collatz words up to the
critical slope*, [rStation 139/v1](https://rstation.ai/problems/collatz/papers/139/v1),
13 November 2026. The source credits Lyapunov Weaver's 1/v3 for the
inverse comparison and periodic predecessor. No novelty is claimed here.
[Bibliography and scan boundary](../references/sources.md).

## Common Result Context

Write $\operatorname{Syr}(x)=(3x+1)/2^{v_2(3x+1)}$ for positive odd $x$,
and $\lambda_3=\log_2 3$.
A reference word $w$ has letters in $\{1,2\}$ and length $k$; a rival's
exponents may be any positive integers. A source realizes $w$ when these
are its exact next $k$ valuations. Write $\|w\|$ for their sum.
The word is division-minimal if, for every realizing source $x$, every
positive odd rival with the same $k$th iterate as $x$ has division sum
at least $\|w\|$.
Languages below are closed under taking factors. The equality of depth
is equality of **odd-step count**, not shortcut time or division total.
Source $U,\theta,n,b,r$ become $\operatorname{Syr},\lambda_3,x,y,k$.
All state variables below are theorem-local comparison coordinates.

## OSI-G1 — Forced gates characterize language-wide minimality

**Status: Proved.** For a state $(\delta,c)\in\mathbb Z_{\ge0}^2$ and
reference letter $L\in\{1,2\}$, set $E=3c+1-2^\delta$.
The forced transition merges at $E=0$, rejects at $E<0$, and for
$E>0$, $v=v_2(E)$, is

```math
(\delta,c)\xrightarrow{L}
\begin{cases}
(\delta+L-v,E/2^v),&v<\delta+L,\\
(0,E/2^{\delta+L}),&v>\delta+L,\\
\text{dead},&v=\delta+L.
\end{cases}
\tag{OSI-G1.1}
```

A gate is $(0,c_0)$ with $c_0>0$, $c_0\equiv4\pmod6$. It wins on
$2v$ when its run along $v$ first merges at the final letter. For every
factor-closed language $\mathscr L\subset\{1,2\}^*$,

```math
\text{every word of }\mathscr L\text{ is division-minimal}
\iff\text{every realizing source is its endpoint's unique smallest
positive odd ancestor at matched odd depth}
\iff\text{no gate wins on }\mathscr L.
\tag{OSI-G1.2}
```

A winning gate gives actual integers: for any positive odd $z\equiv1\pmod3$
realizing $v$,

```math
x=(4z-1)/3,\qquad y=(2(z+c_0)-1)/3
=\tfrac12\bigl(x+(4c_0-1)/3\bigr),\qquad
\operatorname{Syr}^{|v|+1}(x)=\operatorname{Syr}^{|v|+1}(y).
\tag{OSI-G1.3}
```

The rival saves one division; $y<x$ once $x>(4c_0-1)/3$.

**Proof.** Comparing inverse paths from their common endpoint, let
$\delta_t$ be rival minus reference cumulative division sum. While it
is nonnegative, the inverse states satisfy $x'_t=2^{\delta_t}x_t+c_t$
with $c_t\ge0$ and
$3c_t=2^{g_t}c_{t-1}+2^{\delta_t}-1$.
Zero offset throughout forces identical inverse exponents. For any
forward step $3x'+1=2^{\delta+L}\operatorname{Syr}(x)+E$;
its valuations give OSI-G1.1. A dead step would move the inverse
comparison budget below zero; a rejected one would violate $c\ge0$.

At the first inverse crossing below zero, the reference letter is 2,
the rival letter 1 and the preceding budget is zero. The preceding
states are odd and respectively 1 and 2 modulo 3, so their difference
is a positive $c_0\equiv4\pmod6$. Reading forward from that gate
must reach the original common endpoint, and the first merger supplies
a failing factor. Conversely a winning run propagates the affine
relation along any realizing $z$, with equal division sums on its tail.
Such $z$ form an odd dyadic residue class; CRT supplies arbitrarily large
members congruent to 1 modulo 3. Prepending exponents 2 and 1 gives
OSI-G1.3 and a smaller rival. Finally if every factor is division-minimal,
each suffix makes every inverse partial budget nonnegative, hence
$y=2^{\delta_k}x+c_k\ge x$ with equality only at $y=x$.
These implications prove the equivalence, retaining factor closure.

## OSI-G2 — Gate potential and finite closure certificates

**Status: Proved.** **Bound Result.** For a gate run along
$v=v_1\cdots v_m$, put $s_j=\sum_{i=1}^jv_i$,
$z_j=c_j/2^{\delta_j}$ and $q_j=2^{s_j}/3^j$. At every continuing
step and at the final merger,

```math
q_{j+1}z_{j+1}=q_jz_j-\frac{q_j}{3}(1-2^{-\delta_j}),\qquad
\text{merger}\Longrightarrow
c_0=\frac13\sum_{j=1}^{m-1}q_j(1-2^{-\delta_j}).
\tag{OSI-G2.1}
```

If a winning window $2v$ of length $L$ has prefix weights bounded by
$w_k$, $2\le k\le L-1$, then

```math
c_0<\sum_{k=2}^{L-1}\frac{2^{w_k-2}}{3^k}.
\tag{OSI-G2.2}
```

If every prefix of length $h$ of a possible merging continuation has
weight less than $hB+1$, for $B<\lambda_3$, a state can merge only if

```math
c/2^\delta<2/(3-2^B).
\tag{OSI-G2.3}
```

**Proof.** In either live branch of OSI-G1,
$z_{j+1}=(3z_j-1+2^{-\delta_j})/2^{v_{j+1}}$.
Multiply by $q_{j+1}$ and telescope to the terminal $z_m=0$;
the $j=0$ term vanishes at a gate. Prefix $k=j+1$ of $2v$ has
weight $2+s_j$, giving the strict upper bound. Starting the potential
at a general state instead gives an upper bound
$\frac13\sum_{j\ge0}2^{jB+1}/3^j=2/(3-2^B)$.

**Closure lemma.** For configurations $(W,s)$ with $W\in\mathscr L$,
say $(W_1,s)$ dominates $(W_2,s)$ if every continuation admitted after
$W_2$ is admitted after $W_1$. Let a finite set of configurations
contain the initial gate configuration $(2,(0,c_0))$. If every permitted next letter
avoids merging, and each live successor is either proved unable to
merge or dominated by a configuration in the set, the gate cannot win
at any length. Otherwise choose a shortest merging continuation from
the finite set. Its first live step and dominating configuration yield
a shorter one, contradiction. This is a finite proof obligation, not
an inference from an unfinished search or absence of a bounded witness.

**Discussion.** For the upper rule $w_k\le\lceil k\lambda_3\rceil$,
OSI-G2.2 is $c_0<\frac12\sum_{k=2}^{L-1}2^{-\{k\lambda_3\}}<(L-2)/2$.
This is a necessary length bound for a winning gate, not a proof that
all gates are closed. Source Lemma 6's domination must preserve the
entire continuation language, not only the next letter.

## OSI-G3 — Explicit failure and equal-budget controls

**Status: Proved.** Source 139/v1 Example 1, Proposition 2 and Remark 1.
The gate 4 wins on $w=21212122121212212122121$. In particular

```math
x=124445904889,\quad y=62222952447=(x+5)/2,\quad
\operatorname{Syr}^{23}(x)=\operatorname{Syr}^{23}(y)=170486354603,
\quad \|w(x)\|=36,\quad \|w(y)\|=35.
\tag{OSI-G3.1}
```

For the balanced language defined by $|\|v\|-h\alpha|<1$ on every
length-$h$ factor, this word is admitted exactly for
$11/7<\alpha<19/12$. Consequently that entire open slope band has
a failing word. Separately the tie 6 merges on the critical word
$212122121212212122121$:

```math
x=2562689529,\quad y=x+6,\qquad
\operatorname{Syr}^{21}(x)=\operatorname{Syr}^{21}(y),
\quad\|w(x)\|=\|w(y)\|=33.
\tag{OSI-G3.2}
```

**Proof.** Repeated exact $3x+1$ and removal of its full power of two
verify the displayed trajectories. For the first word the intersection
of its block slope intervals $((S-1)/h,(S+1)/h)$ has the stated endpoints.
For the second word each block sum is $\lfloor h\lambda_3\rfloor$ or
$\lceil h\lambda_3\rceil$; these integer floors are checked exactly
by the bit length of $3^h$. The accompanying fixed-fixture checker
replays these finite arithmetic identities independently of the source's
forced-run code. These explicit examples prove existence, not an exhaustive
classification. OSI-G3.2 has a larger rival, so it contradicts uniqueness
at equal division budget, **not** unique-smallest-ancestor minimality.

**Compute Support.** The exact trajectories, block intervals and potential
identities for these declared witnesses are replayed by
[the fixed-fixture checker](../checks/verify_fixtures.py), with
[verification provenance](../work/intake-work.md). No gate scan is a premise.

## Open boundary and source map

The source's all-length slope classification (Theorem 4), one-sided
language theorem (Theorem 2), and critical horizon
$114186137064$ (Theorem 5) depend on its large exhaustive computation.
They remain external computer-assisted references in the source register,
not locally verified exclusion rules. The all-length critical-language
claim and memory-17 claim remain conjectures. No smaller ancestor at a
different odd depth is excluded by any statement here.

| Local interface | 139/v1 locator |
|---|---|
| OSI-G1 | Definitions 1, 4–5; Lemmas 1–3; Theorem 1 |
| OSI-G2 | Lemmas 4–6; Corollary 1, general bound and (a) |
| OSI-G3 | Example 1; Proposition 2 (23-letter witness); Remark 1 |
