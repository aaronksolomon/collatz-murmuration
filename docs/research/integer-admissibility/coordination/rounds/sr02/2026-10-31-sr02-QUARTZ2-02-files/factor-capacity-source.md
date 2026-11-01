# QZALT2 — Connected factor capacity, launch height, and one joint defect budget

New analytic scratch successor for QUARTZ2, 2026-10-31 America/Los_Angeles. QUARTZ2 and QZALT2 independently developed overlapping parts of the joint-resource argument and are material coauthors. Independent semantic review and strongest-prior comparison are required before promotion. No numerical execution, numerical search, or remote publication was performed. This note does not edit the already reviewed connected-window appendix.

## Orientation

The preceding construction chose a large ordinary integer lift to attain a whole balanced first-hit word. For its **fixed-head/fixed-tail maximal-completion family**, this note proves that a polynomial-height launch is impossible as the word length grows: a long unchanged mechanical core cannot provide enough distinct finite parity factors for one connected path of distinct bounded integers. This is a complete statement about that specified word family, not all bounded-coefficient or balanced-word languages.

The same finite factor injection also combines with the existing exact first-hit delay cost to give a target-facing trade-off between maximum advance, number of advanced odd positions, and **one** mechanical numerator defect. Its scalar square-root consequence must be compared with the canonical Farey/CBR/IATI stack before novelty credit. The factor-injectivity mechanism itself is an existing prior.

## 1. Finite native-path factor capacity

Let $v_0,\ldots,v_N$ be one positive ordinary-integer Collatz trajectory with source word $W$ of length $N$. Assume its source states $v_0,\ldots,v_{N-1}$ are distinct. Let $P$ be an upper bound on these states and choose an integer $b\ge1$ with $2^b>P$.

Every length-$b$ word entirely inside $W$ is native at its actual starting state. If two such factors were equal, their entrance states would be congruent modulo $2^b$ by the inverse-cylinder bijection. Since both lie strictly between zero and $2^b$, they would be equal, contradicting distinctness. Therefore, for $b\le N$,

```math
p_W(b)\ge N-b+1.
```

This is the finite-path version of the existing IATI integer-factor mechanism. Full-$D$ admission is one sufficient way of supplying the actual distinct cyclic states; it is not needed when a connected finite path already supplies them. A native first-descent segment has distinct states: any earlier repeated state would force its final lower value to equal an already encountered value at least its entrance. A block of length at most the least period of an actual cycle also has distinct source states; its final endpoint may repeat the first only when the block is the full period.

## 2. The irrational reference word has at most b+1 factors

Put $\lambda=\log_2 3$, $\alpha=1/\lambda$, and let $V$ be the infinite word with ones at $f_j=\lfloor j\lambda\rfloor$. Equivalently,

```math
V_i=\lceil(i+1)\alpha\rceil-\lceil i\alpha\rceil.
```

A factor of length $b$ depends only on the fractional intercept $\{i\alpha\}$. Its only possible changes occur at the $b+1$ distinct circle points $0,-\alpha,\ldots,-b\alpha$ modulo one. These partition the circle into $b+1$ arcs. At a boundary the ceiling convention agrees with one adjacent arc and adds no additional factor. Thus

```math
p_V(b)\le b+1.
```

For $N=\lceil A\lambda\rceil$, the length-$N$, weight-$A$ first-hit reference $W_A^{\rm ref}$ with odd positions $f_0,\ldots,f_{A-1}$ agrees with $V$ at every position $0,\ldots,N-2$. At position $N-1=f_A$ it omits the next one, allowing the terminal coefficient contraction. This last-bit exception is retained in all window counts below.

## 3. Exact unchanged core of the fixed-end maximal completion

Use the hypotheses and completed word of `resume-connected-appendix.md`: fixed expanding head $H$ of length $h$, weight $a$; fixed safe tail $B$ of length $t$, weight $k$; every tail suffix coefficient at most $\beta<R$; and nonnegative middle counts. Define constants independent of $A$ by

```math
E=f_a,\qquad
q_0=\left\lceil\frac{t-k}{\lambda-1}\right\rceil,\qquad
C=\lceil q_0\lambda\rceil.
```

The full tail contracts, so $t>k\lambda$, which gives $q_0\ge k+1$ and $C>t$. The completed middle positions are

```math
p_j=\min\{f_j,N-t-(A-k)+j\},\qquad a\le j<A-k.
```

**Claim.** $W_A$ agrees exactly with $V$ throughout the physical interval $[E,N-C)$, when this interval is nonempty.

**Proof.** Put $q=A-j$. For $q\ge q_0$,

```math
N-t+k-q-f_j
=\lceil\varepsilon+q\lambda\rceil-(t-k+q)\ge0,
\qquad \varepsilon=N-A\lambda\in(0,1),
```

because $q(\lambda-1)\ge t-k$. Hence every such middle odd stays at $f_j$.

For the later middle indices, $q\le q_0-1$. Their original positions obey

```math
f_j=N-\lceil\varepsilon+q\lambda\rceil\ge N-C,
```

since $\varepsilon+q\lambda<1+(q_0-1)\lambda<q_0\lambda$. Their linear capped positions also satisfy

```math
N-t+k-q\ge N-(t-k+q_0-1)\ge N-C.
```

Thus no late moved odd enters $[E,N-C)$. All tail odds lie at or after $N-t>N-C$, and all head odd changes lie strictly before $E=f_a$, because $h\le f_a$. The final omitted reference bit is in the excluded end region. This proves the claim. $\square$

### Forced exponential height for the entire specified completion family

Suppose this $W_A$ has any native realization with distinct source states and peak $P$. Put

```math
b=\lceil\log_2(P+1)\rceil.
```

If the central core has length at least $b$, it contains $N-E-C-b+1$ entirely internal $b$-windows. They are all distinct native factors, but there are at most $b+1$ reference factors. Thus $N-E-C\le2b$. If the core is shorter than $b$, the same inequality is automatic. Therefore

```math
\boxed{N\le E+C+2\lceil\log_2(P+1)\rceil,\qquad
P+1>2^{(N-E-C-2)/2}.}
```

The earlier coefficient envelope gives $P<K(x+A/3)$ at any positive native entrance $x$ of this word, with fixed $K=\max(K_H,3\,2^t)$. Hence every realization with distinct source states satisfies

```math
\boxed{x>\frac{2^{(N-E-C-2)/2}-1}{K}-\frac A3.}
```

This applies to **all** native first-descent realizations of the fixed-end maximal-completion family, not only the deliberately chosen large lifts. Since $E,C,K$ are fixed, a polynomial entrance is impossible along unbounded $A$. This is narrower than a lower bound for every word satisfying a bounded-delay or bounded-coefficient condition: those larger languages need not possess this unchanged central core.

The prior appendix correctly did not infer exponential necessity merely from its chosen lift. The present additional factor-capacity proof supplies necessity for this specific family. It does not establish exponential necessity for a complete broader balancing language.

## 4. General target-facing first-hit trade-off

Now let $W$ be **any** coefficient-first-hit word of length $N>2$, weight $A$, realized on one positive native trajectory whose source states are distinct. Let its entrance be $v$. The last source bit must be zero, so first crossing implies $N-1<A\lambda<N$ and therefore $N=\lceil A\lambda\rceil$.

Let its odd positions and delays be

```math
p_j=f_j-d_j,\qquad d_j\ge0,\quad d_0=0,
\qquad r=\#\{j:d_j>0\},\qquad d=\max_jd_j.
```

Use the **single exact normalized numerator defect**

```math
q_j=\frac{2^{f_j}}{3^{j+1}}>\frac16,\qquad
\Delta=\sum_{j=0}^{A-1}q_j(1-2^{-d_j})
=\frac{F_A-\rho(W)}{3^A}.
```

This is the AOP-R21/R40 mechanical defect, not an additional cost ledger.

### Peak and factor demand

Every proper coefficient peak is below $3\,2^d$, and the normalized affine prefix contribution is at most $A/3$. Thus all source states satisfy

```math
P<2^d(3v+A).
```

Define integers

```math
B_v=\lceil\log_2(3v+A)\rceil,\qquad b=d+B_v.
```

Then $2^b>P$. Moving $r$ odd positions changes at most $2r$ bits of the aligned reference word: let its actual Hamming distance be $s\le2r$. Work only in the length-$N-1$ prefix, avoiding the reference's final-bit exception. It contains $N-b$ length-$b$ windows when $b\le N-1$. At most $sb$ of these windows meet a changed bit. All actual windows are distinct; all unaffected windows belong to the at-most-$b+1$ reference repertoire. Hence

```math
N-b-sb\le b+1,
\qquad
\boxed{N-1\le(s+2)b\le(2r+2)(d+B_v).}
```

For $b>N-1$, the same bound is automatic. This is the first joint demand: a small peak makes the native cylinder shallow, while a small number of advances leaves too few different factors.

### One combined slot/height cost; no duplicated charge

Temporal order gives $d_{j+1}\le d_j+1$, the AOP-R40 mechanism. If $r>0$, then $d\ge1$ and one can choose distinct advanced slots at levels $1,\ldots,d$. Their combined defect exceeds

```math
\frac16\sum_{\ell=1}^d(1-2^{-\ell})
=\frac{d-1+2^{-d}}6.
```

Each of the other $r-d$ advanced slots costs strictly more than $1/12$. These are **disjoint sets of slots**, so their costs may be combined without counting any existing defect twice:

```math
\boxed{
\Delta>
\frac{d-1+2^{-d}}6+\frac{r-d}{12},
\qquad
12\Delta>r+d-2+2^{1-d}.}
```

Using the factor demand now yields, for $r>0$,

```math
\boxed{
\Delta>
\frac1{12}\left[
\frac{N-1}{2(d+B_v)}+d-3+2^{1-d}
\right].}
```

This retains the actual maximum advance $d$ and is the main joint-resource statement. It does not add the factor bound and AOP-R40 as if they were independent physical losses.

Putting $b=d+B_v$ and applying AM-GM to $(N-1)/(2b)+b$ gives the weaker scalar consequence

```math
\boxed{
\Delta>\frac{\sqrt{2(N-1)}-B_v-3}{12}.}
```

If $r=0$, then $d=\Delta=0$, and the separately valid factor demand is $N-1\le2B_v$. The strict inequalities above must not be applied to this zero-defect case without first excluding it.

### Exact active-row transport, without numeric optimization

For an actual least-period SR02 cycle, every source state on any of its full/proper first-hit blocks is distinct within that block. SRNP gives first-hit entrances at most $961387$ (the minimum/canonical cap is $960407$, while the other proper-hit endpoint may add at most $980$), and $A\le6597$. Therefore

```math
3v+A\le3\cdot961387+6597<2^{22},\qquad B_v\le22.
```

Every first-hit block has $N\ge485$, so $N-1\le2B_v$ is impossible: here $r>0$ is forced. The generic theorem consequently gives the target-valid conditional bounds

```math
\Delta>
\frac1{12}\left[
\frac{N-1}{2(d+22)}+d-3+2^{1-d}
\right],\qquad
\Delta>\frac{\sqrt{2(N-1)}-25}{12}.
```

The first display weakens $B_v$ to its uniform bound; it remains a necessary condition on the **same actual block**. Neither bound by itself establishes that the exact endpoint-required defect is incompatible. Comparison with the strongest licensed first-hit budgets, canonical Farey-defect results, and both actual proper blocks remains necessary.

## 5. Provenance and review boundary

- The exact cylinder injectivity is old infrastructure. IATI-R1.E08 explicitly uses finite internal factor counting, there supplied by full-$D$ cyclic admission and its Green height bounds. The present finite-path statement instead assumes actual distinct native source states and uses the direct first-hit coefficient envelope. This is a scope/assembly change, not a claim to have invented factor counting.
- The symbolic fixed-head/fixed-tail completion is Q2-H, with the independently reviewed new $\beta<R$ feasibility extension in the preceding appendix.
- The defect definition and $d_{j+1}\le d_j+1$ level cost are AOP-R21/R40. The joint slot accounting retains their same defect and makes the nonduplication explicit.
- AOP-R42 is coefficient-language completion; IATI-R8.B supplies the native CRT cylinders. Neither citation alone turns a prescribed bounded root into this whole connected realization. The new large-lift construction and its forced-height restriction have distinct roles.
- The final square-root corollary is a candidate cross-source synthesis. Prior audit must compare the canonical Farey-defect and CBR/IATI statements before assigning new theorem credit. No claim that the entire target row is excluded is made.

This note contains no numerical optimization, census, row expansion, Lean check, or external computation. The proposed next discriminator is exact comparison of the same-block defect demand with its licensed return budget, preserving the full-period and both proper-hit orientations.
