# BISON10 B3 — Diverse legal parents inside TF/R0

Created 2026-10-02 12:59 -0700. Owner BISON10/01.
Status: author proof, independent review pending; not promoted.
Dependency: [B2 / TF-R0](trace-forest-r0.md), also awaiting independent review.

## Question resolved

An exponential number of parent descriptions need not by itself establish growing pattern diversity within one parent. This note supplies that missing combinatorial step. It does not infer difficulty from runtime or count multiple descriptions of one orbit as independent resources.

For each sufficiently large positive coprime row in B2's near-critical stratum, there are exponentially many bounded-height legal parents with a polynomially growing number of distinct cyclic factors at the observation scale. Every such parent is covered by B2's separate-window construction. Thus that construction is not restricted to one mechanical word or to a bounded repertoire of local patterns.

## B3 statement

Let $n=u+z$, $0<z<u$, $\gcd(u,z)=1$, $D=2^n-3^u>1$ and $0<\ell=\log(2^n/3^u)\le1/u$. Fix $0<\eta<1$ and set

```math
k=\lfloor(1-\eta)\log_9u\rfloor,\qquad m=2k,
\qquad p=\lfloor2^{m/4}\rfloor.
```

For all sufficiently large such rows, there are at least

```math
\exp\bigl((\tfrac12\log2-o(1))u\bigr)
\tag{B3.1}
```

canonical legal parents satisfying $L_t\in\{0,1\}$, at least $u/5$ positive-height phases, and more than $p$ distinct cyclic length-$m$ factors in their actual gap word $g$.

Here the lower bound means that the logarithm of the number, divided by $u$, has liminf at least $(\log2)/2$ along the declared row sequence. No numerical cutoff is claimed. Since

```math
2^{m/4}=2^{k/2}
=u^{(1-\eta)\log2/(2\log9)+o(1)},
\tag{B3.2}
```

the number of distinct observed factors is unbounded, indeed polynomially growing. The estimate is intentionally conservative.

With $H=1$, $\theta=1/5$ and fixed $\beta\ge1$, these parents satisfy B2.1. They therefore admit B2's bounded all-phase local trace forests and same-root product bracketing. Their exact parent-zero, J2 and global successor equations remain omitted.

## Proof

### A. Independent legal height choices

Write $a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$. Let

```math
\mathcal E=\{t\in\{1,\ldots,u-1\}:a_{t-1}=1\},\qquad N=|\mathcal E|=z-1.
```

The count follows because $\sum_ta_t=z$ and $a_{u-1}=1$. For every subset $S\subseteq\mathcal E$ of size $\lfloor N/2\rfloor$, put $L_t=1$ on $S$ and $L_t=0$ elsewhere, including the root and endpoint.

Every upward jump from zero to one occurs at an edge with $a_t=1$. Downward jumps and constant heights satisfy the legal inequality automatically. Thus $L_{t+1}\le L_t+a_t$ everywhere. The associated gap word is

```math
g_t=a_t+L_t-L_{t+1}\in\{0,1,2\},\qquad \sum_tg_t=z.
```

Different height choices give different rooted words: the recurrence $L_{t+1}=L_t+a_t-g_t$, starting at $L_0=0$, reconstructs the heights from the word. This injectivity is used only for counting legal words, not as a new zero criterion.

Because $D>0$, $n/u>\log_2 3>3/2$ and hence $z>u/2$. Therefore $N>u/2-1$, and $\lfloor N/2\rfloor\ge u/5$ for sufficiently large $u$. The number of these legal words is at least

```math
\binom N{\lfloor N/2\rfloor}\ge\frac{2^N}{N+1}
\ge\exp\bigl((\tfrac12\log2-o(1))u\bigr).
\tag{B3.3}
```

Each gap word has least cyclic period $u$. Otherwise repetition by an integer factor greater than one would divide both its length $u$ and its gap sum $z$, contradicting coprimality. This combinatorial least period does not create an integer orbit.

### B. Words with a small factor dictionary are too few

Consider arbitrary words of length $u$ over the three-symbol alphabet, not only legal ones. Let $\mathsf p_g(m)$ denote the number of distinct cyclic length-$m$ factors. If $\mathsf p_g(m)\le p$, all its complete nonoverlapping length-$m$ blocks lie in some dictionary of at most $p$ words from the $3^m$ possibilities.

There are at most $(p+1)(3^m)^p$ such dictionaries. Given a dictionary, at most $p^{\lfloor u/m\rfloor}$ choices remain for the complete blocks, and at most $3^m$ choices for the final incomplete block. Thus the number of low-diversity words is at most

```math
(p+1)3^{m(p+1)}p^{\lfloor u/m\rfloor}.
\tag{B3.4}
```

This is an upper bound: it ignores adjacency compatibility and cyclic constraints, so it cannot undercount the low-diversity class.

For $p=\lfloor2^{m/4}\rfloor$ and the displayed logarithmic $m$,

```math
mp=o(u),\qquad \log p\le(m/4)\log2.
```

Taking logarithms in (B3.4) yields

```math
\log\#\{g:\mathsf p_g(m)\le p\}
\le(\tfrac14\log2+o(1))u.
\tag{B3.5}
```

This is exponentially smaller than (B3.3). Subtracting the low-diversity words leaves the lower bound (B3.1), with every remaining legal word satisfying $\mathsf p_g(m)>p$.

### C. Same-parent transfer to the trace construction

Each surviving word has its own canonical legal height profile, not a profile assembled from unrelated windows. Its height cap and positive-height density are exactly the hypotheses of B2. With fixed $\beta$,

```math
k^2 3^\beta9^k\ell
\le O_\beta((\log u)^2u^{-\eta})\longrightarrow0.
```

B2 therefore applies to that same full parent. The centered windows cover its length-$2k$ factors. The many factors and all local trajectories occur within one declared parent/assignment object; they are not pooled across different parents.

Their local nodes at repeated phase labels are still allowed to be different representatives. That is the precise missing gluing equation. Factor diversity does not restore it. This proves B3.

## What is and is not excluded

The result defeats an implication from these retained data alone to original-parent incidence: bounded heights, a common admissible root, all phase-indexed local integer traces, growing pattern diversity, shared same-root ceilings and scalar product bracketing can coexist with zero selected-successor incidence.

It does not defeat a theorem using exact discrete product equality, stronger same-state inventories, full-D closure, or required identifications between windows. It also does not assert prime determinant supply or that every stronger-prior survivor has height one. A fixed independently licensed basin floor can be incorporated eventually by B2's diverging node floor, but no finite numerical basin-surviving example is asserted here.

## Next discriminator

The immediate remaining arithmetic question is not whether the local language can be made more diverse. It is whether a necessary same-parent equation forces two local representatives to coincide or forces the exact product demand to be attained incompatibly with the word. A bounded replay can test the construction's arithmetic implementation, not establish this asymptotic counting proof or solve that missing equation.
